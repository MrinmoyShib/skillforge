"""
Unit tests for accounts services.
"""
from unittest.mock import patch

import pytest
from django.contrib.auth import get_user_model
from django.db import transaction

from apps.accounts.models import UserProfile
from apps.accounts.services.auth_services import (
    token_blacklist_refresh,
    user_authenticate,
    user_generate_otp,
    user_generate_tokens,
    user_profile_update,
    user_register,
)

User = get_user_model()


@pytest.mark.django_db
class TestAuthServices:
    def test_user_register_creates_user_and_profile(self):
        user = user_register(
            username="testdev",
            email="testdev@example.com",
            password="SecurePassword123!",
            display_name="Test Developer"
        )
        assert user.id is not None
        assert user.username == "testdev"
        assert user.email == "testdev@example.com"
        assert user.check_password("SecurePassword123!")

        profile = UserProfile.objects.get(user=user)
        assert profile.display_name == "Test Developer"
        assert profile.total_xp == 0
        assert profile.current_level == 1

    def test_user_register_default_display_name(self):
        user = user_register(
            username="coder99",
            email="coder99@example.com",
            password="SecurePassword123!"
        )
        profile = UserProfile.objects.get(user=user)
        assert profile.display_name == "coder99"

    def test_user_authenticate_with_username_and_email(self):
        user = user_register(
            username="alexsmith",
            email="alex@example.com",
            password="SecurePassword123!",
            is_active=True
        )
        # Auth via username
        auth_user_1 = user_authenticate(username="alexsmith", password="SecurePassword123!")
        assert auth_user_1 == user

        # Auth via email
        auth_user_2 = user_authenticate(username="alex@example.com", password="SecurePassword123!")
        assert auth_user_2 == user

        # Wrong password
        assert user_authenticate(username="alexsmith", password="WrongPassword") is None

    def test_user_generate_tokens_and_blacklist(self):
        user = user_register(
            username="tokenuser",
            email="token@example.com",
            password="SecurePassword123!"
        )
        access_token, refresh_token = user_generate_tokens(user=user)
        assert isinstance(access_token, str) and len(access_token) > 0
        assert isinstance(refresh_token, str) and len(refresh_token) > 0

        # Blacklist refresh token
        success = token_blacklist_refresh(refresh_token_str=refresh_token)
        assert success is True

    def test_user_profile_update(self):
        user = user_register(
            username="updateuser",
            email="update@example.com",
            password="SecurePassword123!"
        )
        profile = user_profile_update(
            user=user,
            display_name="Updated Name",
            bio="Building awesome things",
            location="Berlin, Germany"
        )
        assert profile.display_name == "Updated Name"
        assert profile.bio == "Building awesome things"
        assert profile.location == "Berlin, Germany"

    @pytest.mark.django_db(transaction=True)
    def test_user_otp_dispatch_on_commit_only(self):
        from unittest.mock import patch

        from django.db import transaction

        from apps.accounts.services.auth_services import user_generate_otp

        user = User.objects.create_user(username="txuser", email="txuser@example.com", password="password")

        with patch("apps.accounts.services.auth_services.send_otp_email_task.delay") as mock_delay:
            # 1. Rolled-back transaction should NOT dispatch task
            try:
                with transaction.atomic():
                    user_generate_otp(user)
                    raise RuntimeError("Simulated failure before commit")
            except RuntimeError:
                pass

            mock_delay.assert_not_called()

            # 2. Committed transaction DOES dispatch task
            with transaction.atomic():
                user_generate_otp(user)

            mock_delay.assert_called_once_with(
                email="txuser@example.com",
                username="txuser",
                otp_code=mock_delay.call_args[1]["otp_code"]
            )

    @pytest.mark.django_db(transaction=True)
    def test_user_otp_dispatch_fallback_to_sync_apply(self):
        user = User.objects.create_user(username="fallbackuser", email="fb@example.com", password="password")

        with patch("apps.accounts.services.auth_services.send_otp_email_task.delay", side_effect=Exception("Redis down")), \
             patch("apps.accounts.services.auth_services.send_otp_email_task.apply") as mock_apply:
            with transaction.atomic():
                code = user_generate_otp(user)

            mock_apply.assert_called_once_with(kwargs={
                "email": "fb@example.com",
                "username": "fallbackuser",
                "otp_code": code,
            })

    def test_user_authenticate_case_insensitive_username(self):
        User.objects.create_user(username="AliceDev", email="alice@example.com", password="SecurePassword123!")
        
        # Exact match
        auth_exact = user_authenticate(username="AliceDev", password="SecurePassword123!")
        assert auth_exact is not None
        assert auth_exact.username == "AliceDev"

        # Lowercase match
        auth_lower = user_authenticate(username="alicedev", password="SecurePassword123!")
        assert auth_lower is not None
        assert auth_lower.username == "AliceDev"

        # Uppercase match
        auth_upper = user_authenticate(username="ALICEDEV", password="SecurePassword123!")
        assert auth_upper is not None
        assert auth_upper.username == "AliceDev"

    def test_cleanup_unverified_accounts_task(self):
        from datetime import timedelta

        from django.utils import timezone

        from apps.accounts.models import EmailVerificationOTP
        from apps.accounts.tasks import cleanup_unverified_accounts_task
        from apps.problems.models import Category, Problem
        from apps.progress.models import UserProgress
        from apps.submissions.models import Submission, SubmissionStatus

        now = timezone.now()
        # Stale pending registration user (even if they clicked resend and invalidated an earlier OTP)
        stale_unverified = user_register(
            username="stale_unverified",
            email="stale@example.com",
            password="Password123!",
            is_active=False,
        )
        EmailVerificationOTP.objects.create(
            user=stale_unverified,
            otp_code="000000",
            purpose="registration",
            is_used=True,  # Superseded by resend
            expires_at=now - timedelta(days=9),
        )
        EmailVerificationOTP.objects.create(
            user=stale_unverified,
            otp_code="123456",
            purpose="registration",
            is_used=False,
            expires_at=now - timedelta(days=8),
        )

        # Suspended legacy/pre-0008 user (is_active=False, email_verified_at=None, last_login=None) with work MUST NOT be deleted
        suspended_legacy = User.objects.create_user(
            username="suspended_legacy",
            email="suspended@example.com",
            password="Password123!",
            is_active=False,
            email_verified_at=None,
            pending_email_verification=False,
        )
        cat, _ = Category.objects.get_or_create(name="Python", slug="python")
        prob = Problem.objects.create(
            title="Legacy Prob",
            slug="py-legacy-prob",
            base_slug="legacy-prob",
            description="d",
            category=cat,
            difficulty="easy",
            challenge_level=1,
            display_order=1,
            language="python",
            is_published=True,
        )
        sub = Submission.objects.create(
            user=suspended_legacy,
            problem=prob,
            language="python",
            source_code="print(1)",
            status=SubmissionStatus.ACCEPTED,
        )
        UserProgress.objects.create(
            user=suspended_legacy,
            problem=prob,
            solved=True,
            xp_awarded=10,
            best_submission=sub,
        )

        # Admin-deactivated verified user MUST NOT be deleted
        banned_user = User.objects.create_user(
            username="banned_verified",
            email="banned@example.com",
            password="Password123!",
            is_active=False,
            email_verified_at=now - timedelta(days=10),
        )

        recent_unverified = user_register(
            username="recent_unverified",
            email="recent@example.com",
            password="Password123!",
            is_active=False,
        )

        stale_active = User.objects.create_user(
            username="stale_active",
            email="active@example.com",
            password="Password123!",
            is_active=True,
            email_verified_at=now - timedelta(days=10),
        )
        User.objects.filter(
            id__in=[stale_unverified.id, suspended_legacy.id, banned_user.id, stale_active.id]
        ).update(date_joined=now - timedelta(days=10))
        User.objects.filter(id=recent_unverified.id).update(
            date_joined=now - timedelta(days=1)
        )

        # Dry run counts ONLY expired pending accounts (1) without deleting anything
        dry_count = cleanup_unverified_accounts_task(older_than_days=7, dry_run=True)
        assert dry_count == 1
        assert User.objects.filter(id=stale_unverified.id).exists()

        # Live cleanup deletes ONLY stale_unverified and reports account count separate from cascade totals
        deleted = cleanup_unverified_accounts_task(older_than_days=7)
        assert deleted == 1
        assert not User.objects.filter(id=stale_unverified.id).exists()
        assert User.objects.filter(id=suspended_legacy.id).exists()
        assert Submission.objects.filter(id=sub.id).exists()
        assert UserProgress.objects.filter(user=suspended_legacy).exists()
        assert User.objects.filter(id=banned_user.id).exists()
        assert User.objects.filter(id=recent_unverified.id).exists()
        assert User.objects.filter(id=stale_active.id).exists()

    def test_registration_otp_failed_attempts_persist_and_lock_out(self):
        from datetime import timedelta

        from django.utils import timezone
        from rest_framework.exceptions import ValidationError

        from apps.accounts.models import EmailVerificationOTP
        from apps.accounts.services.auth_services import user_resend_otp, user_verify_otp

        user = user_register(
            username="otp_lock_user",
            email="otplock@example.com",
            password="Password123!",
            is_active=False,
        )
        otp = EmailVerificationOTP.objects.filter(user=user, purpose="registration", is_used=False).first()
        otp.set_otp("654321")
        otp.save(update_fields=["otp_code"])

        # An unrelated email_change OTP must not interfere with registration verification
        ec_otp = EmailVerificationOTP.objects.create(
            user=user,
            new_email="other@example.com",
            purpose="email_change",
            expires_at=timezone.now() + timedelta(minutes=10),
        )
        ec_otp.set_otp("111111")
        ec_otp.save(update_fields=["otp_code"])

        with pytest.raises(ValidationError):
            user_verify_otp(email="otplock@example.com", otp_code="111111")

        otp.refresh_from_db()
        assert otp.attempts == 1

        for expected_attempts in range(2, 6):
            with pytest.raises(ValidationError):
                user_verify_otp(email="otplock@example.com", otp_code="000000")
            otp.refresh_from_db()
            assert otp.attempts == expected_attempts

        # After 5 wrong attempts, even the real code is rejected
        with pytest.raises(ValidationError):
            user_verify_otp(email="otplock@example.com", otp_code="654321")

        # Bypass 60s cooldown for resend and verify newly issued code resets counter
        EmailVerificationOTP.objects.filter(user=user, purpose="registration").update(
            created_at=timezone.now() - timedelta(minutes=2)
        )
        user_resend_otp(email="otplock@example.com")
        fresh_otp = EmailVerificationOTP.objects.filter(
            user=user, purpose="registration", is_used=False
        ).order_by("-created_at").first()
        assert fresh_otp.id != otp.id
        assert fresh_otp.attempts == 0
        fresh_otp.set_otp("777888")
        fresh_otp.save(update_fields=["otp_code"])

        verified = user_verify_otp(email="otplock@example.com", otp_code="777888")
        assert verified.is_active is True
        assert verified.pending_email_verification is False

    def test_email_change_otp_failed_attempts_persist_and_lock_out(self):
        from rest_framework.exceptions import ValidationError

        from apps.accounts.models import EmailVerificationOTP
        from apps.accounts.services.auth_services import user_confirm_email_change, user_request_email_change

        user = user_register(
            username="ec_lock_user",
            email="eclock@example.com",
            password="Password123!",
            is_active=True,
        )
        user_request_email_change(
            user=user,
            new_email="eclock_new@example.com",
            current_password="Password123!",
        )
        otp = EmailVerificationOTP.objects.filter(
            user=user,
            purpose="email_change",
            is_used=False,
        ).first()
        otp.set_otp("246810")
        otp.save(update_fields=["otp_code"])

        for expected_attempts in range(1, 6):
            with pytest.raises(ValidationError):
                user_confirm_email_change(
                    user=user,
                    new_email="eclock_new@example.com",
                    otp_code="999999",
                )
            otp.refresh_from_db()
            assert otp.attempts == expected_attempts

        # After 5 failures, original code must be refused
        with pytest.raises(ValidationError):
            user_confirm_email_change(
                user=user,
                new_email="eclock_new@example.com",
                otp_code="246810",
            )
        user.refresh_from_db()
        assert user.email == "eclock@example.com"

