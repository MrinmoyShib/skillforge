/**
 * Stage label helpers mapping numeric challenge_level (1..5) and chapter stage keys
 * to learner-facing stage labels.
 */

export const STAGE_LABELS = {
  beginner: 'Beginner',
  intermediate: 'Intermediate',
  expert: 'Expert',
};

export const STAGE_ORDER = ['beginner', 'intermediate', 'expert'];

const LEVEL_TO_STAGE = {
  1: 'beginner',
  2: 'beginner',
  3: 'intermediate',
  4: 'intermediate',
  5: 'expert',
};

export function getStageKey(levelOrStage) {
  if (typeof levelOrStage === 'string') {
    const normalized = levelOrStage.trim().toLowerCase();
    if (STAGE_LABELS[normalized]) {
      return normalized;
    }
    const parsed = Number(normalized);
    if (!Number.isNaN(parsed) && LEVEL_TO_STAGE[parsed]) {
      return LEVEL_TO_STAGE[parsed];
    }
    return 'beginner';
  }
  return LEVEL_TO_STAGE[Number(levelOrStage)] || 'beginner';
}

export function getStageLabel(levelOrStage) {
  const key = getStageKey(levelOrStage);
  return STAGE_LABELS[key] || STAGE_LABELS.beginner;
}

export function getStageBadgeStyle(levelOrStage) {
  const key = getStageKey(levelOrStage);
  if (key === 'intermediate') {
    return 'bg-amber-500/15 text-amber-300 border-amber-500/30';
  }
  if (key === 'expert') {
    return 'bg-rose-500/15 text-rose-300 border-rose-500/30';
  }
  return 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30';
}
