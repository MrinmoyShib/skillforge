import { validators, validate } from '../validators';

describe('validators', () => {
  describe('required', () => {
    it('returns error when value is empty or whitespace', () => {
      expect(validators.required('')).toBe('This field is required');
      expect(validators.required('   ')).toBe('This field is required');
      expect(validators.required(null)).toBe('This field is required');
      expect(validators.required(undefined)).toBe('This field is required');
    });

    it('returns null when value is non-empty', () => {
      expect(validators.required('hello')).toBeNull();
      expect(validators.required(0)).toBeNull();
    });
  });

  describe('email', () => {
    it('returns error for invalid email addresses', () => {
      expect(validators.email('not-an-email')).toBe('Please enter a valid email address');
      expect(validators.email('user@domain')).toBe('Please enter a valid email address');
    });

    it('returns null for valid emails or empty string', () => {
      expect(validators.email('test@example.com')).toBeNull();
      expect(validators.email('')).toBeNull();
    });
  });

  describe('minLength', () => {
    const min5 = validators.minLength(5);
    it('checks minimum length', () => {
      expect(min5('abc')).toBe('Must be at least 5 characters');
      expect(min5('abcde')).toBeNull();
      expect(min5('')).toBeNull();
    });
  });

  describe('maxLength', () => {
    const max5 = validators.maxLength(5);
    it('checks maximum length', () => {
      expect(max5('abcdef')).toBe('Must be no more than 5 characters');
      expect(max5('abcde')).toBeNull();
      expect(max5('')).toBeNull();
    });
  });

  describe('password', () => {
    it('checks password length >= 8', () => {
      expect(validators.password('short')).toBe('Password must be at least 8 characters');
      expect(validators.password('longenoughpassword')).toBeNull();
    });
  });

  describe('passwordsMatch', () => {
    const matcher = validators.passwordsMatch('secret123');
    it('verifies passwords match', () => {
      expect(matcher('wrong')).toBe('Passwords do not match');
      expect(matcher('secret123')).toBeNull();
    });
  });

  describe('username', () => {
    it('validates username format and length', () => {
      expect(validators.username('ab')).toBe('Username must be at least 3 characters');
      expect(validators.username('a'.repeat(31))).toBe('Username must be no more than 30 characters');
      expect(validators.username('invalid username!')).toBe('Username can only contain letters, numbers, underscores, and hyphens');
      expect(validators.username('valid_user-123')).toBeNull();
    });
  });

  describe('validate helper', () => {
    it('returns the first encountered error', () => {
      const error = validate('', validators.required, validators.minLength(5));
      expect(error).toBe('This field is required');
    });

    it('returns null when all validators pass', () => {
      const error = validate('valid_value', validators.required, validators.minLength(3));
      expect(error).toBeNull();
    });
  });
});

