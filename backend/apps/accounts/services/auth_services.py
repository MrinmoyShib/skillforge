"""
Business logic and mutations for authentication and user management.
"""
import secrets
from datetime import timedelta
from typing import Optional, Tuple

from django.contrib.auth import authenticate, get_user_model
from django.db import IntegrityError, transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken
from rest_framework_simplejwt.tokens import RefreshToken

from ..models import EmailVerificationOTP, UserProfile
from ..tasks import (
    send_email_change_otp_task,
    send_email_changed_security_alert_task,
    send_otp_email_task,
)

User = get_user_model()


def user_generate_otp(user: User) -> str:
    """
    Generates a secure 6-digit OTP, stores it in EmailVerificationOTP,
    and dispatches a Celery task to email it to the user.
    """
    code = f"{secrets.randbelow(900000) + 100000}"
    expires_at = timezone.now() + timedelta(minutes=10)

    otp_record = EmailVerificationOTP(
        user=user,
        expires_at=expires_at,
    )
    otp_record.set_otp(code)
    otp_record.save()

    # Dispatch asynchronous email task only after transaction commits successfully
    def _dispatch_otp():
        try:
            send_otp_email_task.delay(
                email=user.email,
                username=user.username,
                otp_code=code
            )
        except Exception:
            # Fallback to synchronous if Celery broker is unavailable in dev
            send_otp_email_task.apply(kwargs={
                'email': user.email,
                'username': user.username,
                'otp_code': code,
            })

    transaction.on_commit(_dispatch_otp)

    return code


def user_register(
    *,
    username: str,
    email: str,
    password: str,
    display_name: str = "",
    is_active: bool = False
) -> User:
    """
    Creates a new User, initializes their UserProfile,
    and sends a 6-digit email verification OTP if inactive.
    """
    normalized_email = email.lower().strip() if email else ""

    with transaction.atomic():
        user = User.objects.create_user(
            username=username.strip(),
            email=normalized_email,
            password=password,
            is_active=is_active,
            email_verified_at=timezone.now() if is_active else None,
            pending_email_verification=not is_active,
        )

        effective_display_name = display_name.strip() if display_name else username.strip()
        UserProfile.objects.create(
            user=user,
            display_name=effective_display_name,
        )

        # Generate and save OTP only if user is inactive (e.g. registration flow)
        if not is_active:
            user_generate_otp(user)

        return user


def _consume_otp_record(otp_queryset, code_to_check: str, on_success):
    """
    Validates an OTP record under a row lock inside transaction.atomic().
    Returns (result, error_detail) without raising inside the transaction so
    failed attempt increments commit rather than rolling back.
    """
    with transaction.atomic():
        otp_record = otp_queryset.select_for_update().order_by('-created_at').first()

        if not otp_record or not otp_record.is_valid():
            return None, {
                'detail': 'Verification code has expired or maximum attempts exceeded. Please request a new code.'
            }

        if not otp_record.check_otp(code_to_check):
            otp_record.attempts += 1
            otp_record.save(update_fields=['attempts'])
            remaining = 5 - otp_record.attempts
            if remaining <= 0:
                return None, {
                    'detail': 'Maximum verification attempts exceeded. Please request a new code.'
                }
            return None, {
                'detail': f'Invalid verification code. {remaining} attempt(s) remaining.'
            }

        otp_record.is_used = True
        otp_record.save(update_fields=['is_used'])
        return on_success(), None


def user_verify_otp(*, email: str, otp: str = "", otp_code: str = "") -> User:
    """
    Verifies a user's 6-digit registration OTP, marks the OTP as used,
    and activates the pending signup account.
    """
    code_to_check = (otp or otp_code).strip()
    normalized_email = email.lower().strip()
    user = User.objects.filter(email__iexact=normalized_email).first()
    if not user:
        raise ValidationError({
            'detail': 'Invalid or expired verification code. Please request a new code.'
        })

    if user.is_active:
        raise ValidationError({'detail': 'Account is already verified. Please log in with your password.'})

    if not user.pending_email_verification:
        raise ValidationError({
            'detail': 'Invalid or expired verification code. Please request a new code.'
        })

    def _activate_user() -> User:
        user.is_active = True
        user.email_verified_at = timezone.now()
        user.pending_email_verification = False
        user.save(update_fields=['is_active', 'email_verified_at', 'pending_email_verification'])
        return user

    otp_qs = EmailVerificationOTP.objects.filter(
        user=user,
        purpose='registration',
        is_used=False,
    )
    activated_user, error_detail = _consume_otp_record(otp_qs, code_to_check, _activate_user)
    if error_detail:
        raise ValidationError(error_detail)
    return activated_user


def user_resend_otp(*, email: str) -> None:
    """
    Generates and sends a new registration OTP for a pending signup user,
    enforcing a 60-second cooldown period.
    """
    normalized_email = email.lower().strip()
    user = User.objects.filter(email__iexact=normalized_email).first()
    if not user or user.is_active or user.email_verified_at is not None or not user.pending_email_verification:
        # Return silently to prevent account enumeration
        return

    # Enforce 60-second cooldown
    last_otp = (
        EmailVerificationOTP.objects
        .filter(user=user, purpose='registration')
        .order_by('-created_at')
        .first()
    )
    if last_otp:
        elapsed = (timezone.now() - last_otp.created_at).total_seconds()
        if elapsed < 60:
            remaining = int(60 - elapsed)
            raise ValidationError({
                'detail': f'Please wait {remaining} second(s) before requesting another code.'
            })

    with transaction.atomic():
        # Invalidate previous unused registration codes and generate new one
        EmailVerificationOTP.objects.filter(
            user=user,
            purpose='registration',
            is_used=False,
        ).update(is_used=True)
        user_generate_otp(user)


def user_authenticate(
    *,
    username: str,
    password: str
) -> Optional[User]:
    """
    Authenticates a user via username or email with password.
    """
    # Check if input is email or case-variant username
    if '@' in username:
        user_obj = User.objects.filter(email__iexact=username).first()
        if user_obj:
            username = user_obj.username
    else:
        user_obj = User.objects.filter(username__iexact=username).first()
        if user_obj:
            username = user_obj.username

    return authenticate(username=username, password=password)


def user_generate_tokens(*, user: User) -> Tuple[str, str]:
    """
    Generates a fresh (access_token, refresh_token) pair for the user.
    """
    refresh = RefreshToken.for_user(user)
    # Add custom claims if needed (e.g. is_staff)
    refresh['is_staff'] = user.is_staff
    jti = refresh.get('jti')
    if jti:
        OutstandingToken.objects.filter(jti=jti).update(token=str(refresh))
    return str(refresh.access_token), str(refresh)


def user_profile_update(
    *,
    user: User,
    username: Optional[str] = None,
    email: Optional[str] = None,
    display_name: Optional[str] = None,
    phone_number: Optional[str] = None,
    bio: Optional[str] = None,
    location: Optional[str] = None,
    avatar_url: Optional[str] = None,
    github_url: Optional[str] = None,
    linkedin_url: Optional[str] = None,
    twitter_url: Optional[str] = None,
    website_url: Optional[str] = None,
) -> UserProfile:
    """
    Updates mutable user and profile fields atomically.
    """
    with transaction.atomic():
        user_update_fields = []
        if username is not None and username.strip():
            user.username = username.strip()
            user_update_fields.append('username')
        if user_update_fields:
            try:
                user.save(update_fields=user_update_fields)
            except IntegrityError:
                raise ValidationError({'detail': 'Username already taken.'})

        profile, _ = UserProfile.objects.select_for_update().get_or_create(user=user)
        profile_update_fields = []

        if display_name is not None:
            profile.display_name = display_name
            profile_update_fields.append('display_name')
        if phone_number is not None:
            profile.phone_number = phone_number
            profile_update_fields.append('phone_number')
        if bio is not None:
            profile.bio = bio
            profile_update_fields.append('bio')
        if location is not None:
            profile.location = location
            profile_update_fields.append('location')
        if avatar_url is not None:
            profile.avatar_url = avatar_url
            profile_update_fields.append('avatar_url')
        if github_url is not None:
            profile.github_url = github_url
            profile_update_fields.append('github_url')
        if linkedin_url is not None:
            profile.linkedin_url = linkedin_url
            profile_update_fields.append('linkedin_url')
        if twitter_url is not None:
            profile.twitter_url = twitter_url
            profile_update_fields.append('twitter_url')
        if website_url is not None:
            profile.website_url = website_url
            profile_update_fields.append('website_url')

        if profile_update_fields:
            profile_update_fields.append('updated_at')
            profile.save(update_fields=profile_update_fields)

        return profile


def user_request_email_change(
    *,
    user: User,
    new_email: str,
    current_password: str
) -> str:
    """
    Validates current password and new email, enforces 60-second cooldown,
    generates a 6-digit OTP, and emails it to the new address.
    """
    if not user.check_password(current_password):
        raise ValidationError({'current_password': 'Current password is incorrect.'})

    normalized_new_email = new_email.lower().strip()
    if normalized_new_email == user.email.lower().strip():
        raise ValidationError({'new_email': 'New email must be different from your current email.'})

    if User.objects.filter(email__iexact=normalized_new_email).exclude(id=user.id).exists():
        raise ValidationError({'new_email': 'A user with that email already exists.'})

    # Enforce 60-second cooldown
    last_otp = (
        EmailVerificationOTP.objects
        .filter(user=user, purpose='email_change')
        .order_by('-created_at')
        .first()
    )
    if last_otp:
        elapsed = (timezone.now() - last_otp.created_at).total_seconds()
        if elapsed < 60:
            remaining = int(60 - elapsed)
            raise ValidationError({
                'detail': f'Please wait {remaining} second(s) before requesting another code.'
            })

    with transaction.atomic():
        # Invalidate previous unused email change codes
        EmailVerificationOTP.objects.filter(user=user, purpose='email_change', is_used=False).update(is_used=True)

        code = f"{secrets.randbelow(900000) + 100000}"
        expires_at = timezone.now() + timedelta(minutes=10)

        otp_record = EmailVerificationOTP(
            user=user,
            new_email=normalized_new_email,
            purpose='email_change',
            expires_at=expires_at,
        )
        otp_record.set_otp(code)
        otp_record.save()

        def _dispatch_email_change_otp():
            try:
                send_email_change_otp_task.delay(
                    new_email=normalized_new_email,
                    username=user.username,
                    otp_code=code
                )
            except Exception:
                send_email_change_otp_task.apply(kwargs={
                    'new_email': normalized_new_email,
                    'username': user.username,
                    'otp_code': code,
                })

        transaction.on_commit(_dispatch_email_change_otp)

    return code


def user_confirm_email_change(
    *,
    user: User,
    new_email: str,
    otp: str = "",
    otp_code: str = ""
) -> Tuple[User, str]:
    """
    Verifies the 6-digit OTP sent to new_email, updates user.email,
    marks OTP as used, and dispatches a security alert to old_email.
    """
    code_to_check = (otp or otp_code).strip()
    normalized_new_email = new_email.lower().strip()

    if User.objects.filter(email__iexact=normalized_new_email).exclude(id=user.id).exists():
        raise ValidationError({'new_email': 'A user with that email already exists.'})

    def _apply_email_change() -> Tuple[User, str]:
        old_email = user.email
        user.email = normalized_new_email
        user.save(update_fields=['email'])

        def _dispatch_security_alert():
            try:
                send_email_changed_security_alert_task.delay(
                    old_email=old_email,
                    username=user.username,
                    new_email=normalized_new_email
                )
            except Exception:
                send_email_changed_security_alert_task.apply(kwargs={
                    'old_email': old_email,
                    'username': user.username,
                    'new_email': normalized_new_email,
                })

        transaction.on_commit(_dispatch_security_alert)
        return user, old_email

    otp_qs = EmailVerificationOTP.objects.filter(
        user=user,
        new_email__iexact=normalized_new_email,
        purpose='email_change',
        is_used=False,
    )
    result, error_detail = _consume_otp_record(otp_qs, code_to_check, _apply_email_change)
    if error_detail:
        raise ValidationError(error_detail)
    return result


def user_change_password(*, user: User, new_password: str) -> None:
    """
    Sets a new password for the user and saves it.
    """
    user.set_password(new_password)
    user.save(update_fields=['password'])

    tokens = OutstandingToken.objects.filter(user=user)
    for token in tokens:
        BlacklistedToken.objects.get_or_create(token=token)


def token_blacklist_refresh(*, refresh_token_str: str) -> bool:
    """
    Blacklists a refresh token to prevent replay attacks.
    """
    try:
        token = RefreshToken(refresh_token_str)
        token.blacklist()
        return True
    except Exception:
        return False

