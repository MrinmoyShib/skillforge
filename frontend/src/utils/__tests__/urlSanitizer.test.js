import { sanitizeUrl } from '../urlSanitizer';

describe('sanitizeUrl', () => {
  it('returns null for empty, null, or non-string inputs', () => {
    expect(sanitizeUrl('')).toBeNull();
    expect(sanitizeUrl(null)).toBeNull();
    expect(sanitizeUrl(undefined)).toBeNull();
    expect(sanitizeUrl(123)).toBeNull();
    expect(sanitizeUrl({})).toBeNull();
  });

  it('rejects protocol-relative URLs', () => {
    expect(sanitizeUrl('//example.com')).toBeNull();
  });

  it('allows valid http and https URLs', () => {
    expect(sanitizeUrl('https://github.com/skillforge')).toBe('https://github.com/skillforge');
    expect(sanitizeUrl('http://example.com/test')).toBe('http://example.com/test');
  });

  it('prepends https:// if protocol is missing', () => {
    expect(sanitizeUrl('example.com/profile')).toBe('https://example.com/profile');
  });

  it('strips control characters and whitespace', () => {
    expect(sanitizeUrl(' https://example.com \n')).toBe('https://example.com/');
  });

  it('returns null for javascript: and other disallowed protocols', () => {
    expect(sanitizeUrl('javascript:alert(1)')).toBeNull();
  });
});

