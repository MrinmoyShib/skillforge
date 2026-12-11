import { getStageKey, getStageLabel, STAGE_LABELS, STAGE_ORDER } from '../tiers';

describe('tiers stage utilities', () => {
  it('maps challenge levels 1-5 to learner stage labels', () => {
    expect(getStageLabel(1)).toBe('Beginner');
    expect(getStageLabel(2)).toBe('Beginner');
    expect(getStageLabel(3)).toBe('Intermediate');
    expect(getStageLabel(4)).toBe('Intermediate');
    expect(getStageLabel(5)).toBe('Expert');
  });

  it('handles string stage keys and numeric strings', () => {
    expect(getStageLabel('beginner')).toBe('Beginner');
    expect(getStageLabel('intermediate')).toBe('Intermediate');
    expect(getStageLabel('expert')).toBe('Expert');
    expect(getStageLabel('3')).toBe('Intermediate');
    expect(getStageKey(4)).toBe('intermediate');
    expect(getStageKey(5)).toBe('expert');
    expect(getStageLabel(null)).toBe('Beginner');
  });

  it('exports ordered stage definitions', () => {
    expect(STAGE_ORDER).toEqual(['beginner', 'intermediate', 'expert']);
    expect(STAGE_LABELS).toEqual({
      beginner: 'Beginner',
      intermediate: 'Intermediate',
      expert: 'Expert',
    });
  });
});
