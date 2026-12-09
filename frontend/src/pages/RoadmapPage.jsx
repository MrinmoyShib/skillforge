import React, { useEffect, useMemo, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router';
import { Button, Card } from '../components/ui';
import { problemService } from '../services/api/problemService';
import { STAGE_LABELS, STAGE_ORDER } from '../utils/tiers';

const TRACK_STORAGE_KEY = 'skillforge_active_track';

const TRACK_OPTIONS = [
  { slug: 'python', label: 'Python' },
  { slug: 'javascript', label: 'JavaScript' },
  { slug: 'cpp', label: 'C++' },
];

const STAGE_DESCRIPTIONS = {
  beginner: 'Build rock-solid fundamentals with variables, conditions, loops, strings, and arrays.',
  intermediate: 'Master recursion, hash maps, sorting, two-pointers, and core algorithmic problem solving.',
  expert: 'Tackle dynamic programming, graphs, shortest paths, trees, and competitive optimization.',
};

function readSavedTrack() {
  try {
    const saved = window.localStorage.getItem(TRACK_STORAGE_KEY);
    if (saved && TRACK_OPTIONS.some((t) => t.slug === saved)) {
      return saved;
    }
  } catch {
    // Ignore storage access failures in restricted environments
  }
  return 'python';
}

function saveTrack(slug) {
  try {
    window.localStorage.setItem(TRACK_STORAGE_KEY, slug);
  } catch {
    // Ignore storage write failures
  }
}

export function RoadmapPage() {
  const { track: routeTrack } = useParams();
  const navigate = useNavigate();

  const initialTrack = useMemo(() => {
    if (routeTrack && TRACK_OPTIONS.some((t) => t.slug === routeTrack)) {
      return routeTrack;
    }
    return readSavedTrack();
  }, [routeTrack]);

  const [activeTrack, setActiveTrack] = useState(initialTrack);
  const [chapters, setChapters] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    if (routeTrack && TRACK_OPTIONS.some((t) => t.slug === routeTrack)) {
      setActiveTrack(routeTrack);
      saveTrack(routeTrack);
    }
  }, [routeTrack]);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    setError('');

    problemService
      .getChapters(activeTrack)
      .then((data) => {
        if (!cancelled) {
          setChapters(Array.isArray(data) ? data : []);
          setLoading(false);
        }
      })
      .catch(() => {
        if (!cancelled) {
          setError('Unable to load the curriculum roadmap right now.');
          setLoading(false);
        }
      });

    return () => {
      cancelled = true;
    };
  }, [activeTrack]);

  const handleSelectTrack = (slug) => {
    setActiveTrack(slug);
    saveTrack(slug);
    navigate(`/learn/${slug}`);
  };

  const groupedChapters = useMemo(() => {
    const groups = {
      beginner: [],
      intermediate: [],
      expert: [],
    };
    chapters.forEach((chapter) => {
      const stageKey = STAGE_ORDER.includes(chapter.stage) ? chapter.stage : 'beginner';
      groups[stageKey].push(chapter);
    });
    return groups;
  }, [chapters]);

  const totals = useMemo(() => {
    return chapters.reduce(
      (acc, ch) => {
        acc.total += ch.total || 0;
        if (typeof ch.solved === 'number') {
          acc.solved += ch.solved;
          acc.hasAuth = true;
        }
        return acc;
      },
      { total: 0, solved: 0, hasAuth: false }
    );
  }, [chapters]);

  const activeTrackLabel =
    TRACK_OPTIONS.find((t) => t.slug === activeTrack)?.label || 'Python';

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      {/* Header & Track Selector */}
      <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6 border-b border-surface-border pb-6">
        <div className="space-y-2">
          <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-brand-400">
            <span>🧭</span>
            <span>Guided Curriculum</span>
          </div>
          <h1 className="text-3xl font-bold text-slate-100">
            {activeTrackLabel} Learning Roadmap
          </h1>
          <p className="text-slate-400 max-w-2xl">
            Follow 30 structured chapters from your first program to advanced algorithms. Pick up right where you left off in any chapter.
          </p>
        </div>

        <div className="flex flex-col sm:flex-row sm:items-center gap-3">
          <div
            className="inline-flex rounded-xl bg-surface-card border border-surface-border p-1"
            role="group"
            aria-label="Select track"
          >
            {TRACK_OPTIONS.map((option) => {
              const selected = activeTrack === option.slug;
              return (
                <button
                  key={option.slug}
                  type="button"
                  onClick={() => handleSelectTrack(option.slug)}
                  aria-pressed={selected}
                  className={`px-4 py-2 rounded-lg text-sm font-semibold transition-colors ${
                    selected
                      ? 'bg-brand-600 text-white shadow-sm'
                      : 'text-slate-400 hover:text-slate-100'
                  }`}
                >
                  {option.label}
                </button>
              );
            })}
          </div>

          <Link
            to="/guide/input-output"
            className="inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700 text-sm font-medium text-slate-200 transition-colors"
          >
            <span aria-hidden="true">📘</span>
            <span>Input &amp; Output Guide</span>
          </Link>
        </div>
      </div>

      {/* Overall Track Progress Summary */}
      {!loading && !error && (
        <Card className="p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="space-y-1">
            <div className="text-sm font-medium text-slate-400">
              {activeTrackLabel} Track Progress
            </div>
            <div className="text-xl font-bold text-slate-100">
              {totals.hasAuth
                ? `${totals.solved} / ${totals.total} challenges solved`
                : `${totals.total} published challenges`}
            </div>
          </div>
          {totals.hasAuth && totals.total > 0 && (
            <div className="w-full sm:w-72 space-y-1.5">
              <div className="flex justify-between text-xs text-slate-400">
                <span>Completion</span>
                <span>{Math.round((totals.solved / totals.total) * 100)}%</span>
              </div>
              <div className="h-2.5 rounded-full bg-slate-800 overflow-hidden">
                <div
                  className="h-full bg-brand-500 rounded-full transition-all duration-300"
                  style={{ width: `${Math.round((totals.solved / totals.total) * 100)}%` }}
                />
              </div>
            </div>
          )}
        </Card>
      )}

      {/* Loading / Error States */}
      {loading && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {Array.from({ length: 6 }).map((_, idx) => (
            <div
              key={idx}
              className="h-36 rounded-2xl bg-surface-card border border-surface-border animate-pulse"
            />
          ))}
        </div>
      )}

      {!loading && error && (
        <Card className="p-8 text-center space-y-3">
          <p className="text-rose-400 font-medium">{error}</p>
          <Button variant="secondary" onClick={() => handleSelectTrack(activeTrack)}>
            Try Again
          </Button>
        </Card>
      )}

      {/* Chapters Grouped by Stage */}
      {!loading && !error && (
        <div className="space-y-10">
          {STAGE_ORDER.map((stageKey) => {
            const stageChapters = groupedChapters[stageKey] || [];
            if (stageChapters.length === 0) return null;

            return (
              <section key={stageKey} className="space-y-4">
                <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-2">
                  <div>
                    <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-brand-400">
                      <span>✦</span>
                      <span>Stage</span>
                    </div>
                    <h2 className="text-2xl font-bold text-slate-100">
                      {STAGE_LABELS[stageKey]}
                    </h2>
                    <p className="text-sm text-slate-400">{STAGE_DESCRIPTIONS[stageKey]}</p>
                  </div>
                  <span className="text-xs font-medium text-slate-400">
                    {stageChapters.length} chapters
                  </span>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  {stageChapters.map((chapter) => {
                    const hasProgress = typeof chapter.solved === 'number';
                    const totalCount = chapter.total || 0;
                    const solvedCount = hasProgress ? chapter.solved : 0;
                    const pct = totalCount > 0 ? Math.round((solvedCount / totalCount) * 100) : 0;
                    const targetSlug =
                      chapter.first_unsolved_problem_slug || chapter.first_problem_slug;
                    const isComplete =
                      hasProgress && totalCount > 0 && solvedCount >= totalCount;

                    return (
                      <Card
                        key={chapter.slug}
                        className="p-5 flex flex-col justify-between gap-4 border border-surface-border hover:border-slate-700 transition-colors"
                      >
                        <div className="space-y-2">
                          <div className="flex items-center justify-between gap-2">
                            <span className="text-xs font-mono uppercase tracking-wider text-brand-400">
                              Chapter {chapter.order}
                            </span>
                            {isComplete ? (
                              <span className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-400">
                                <span aria-hidden="true">✓</span>
                                Completed
                              </span>
                            ) : (
                              <span className="text-xs font-mono text-slate-400">
                                {hasProgress
                                  ? `${solvedCount} / ${totalCount}`
                                  : `${totalCount} challenges`}
                              </span>
                            )}
                          </div>

                          <h3 className="text-lg font-semibold text-slate-100">
                            {chapter.title}
                          </h3>
                          {chapter.summary && (
                            <p className="text-sm text-slate-400 line-clamp-2">
                              {chapter.summary}
                            </p>
                          )}
                        </div>

                        <div className="space-y-3 pt-1">
                          {totalCount > 0 && (
                            <div
                              className="h-2 rounded-full bg-slate-800 overflow-hidden"
                              role="progressbar"
                              aria-valuenow={hasProgress ? pct : 0}
                              aria-valuemin={0}
                              aria-valuemax={100}
                            >
                              <div
                                className={`h-full rounded-full transition-all duration-300 ${
                                  isComplete ? 'bg-emerald-500' : 'bg-brand-500'
                                }`}
                                style={{ width: `${hasProgress ? pct : 0}%` }}
                              />
                            </div>
                          )}

                          <div className="flex items-center justify-between gap-3">
                            <span className="text-xs text-slate-500">
                              {hasProgress
                                ? `${solvedCount} / ${totalCount} solved`
                                : `${totalCount} challenges`}
                            </span>

                            {targetSlug ? (
                              <Link
                                to={`/problems/${targetSlug}`}
                                className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-lg bg-brand-600 hover:bg-brand-500 text-white text-xs font-semibold transition-colors"
                              >
                                <span aria-hidden="true">▶</span>
                                <span>{isComplete ? 'Review' : 'Continue'}</span>
                                <span aria-hidden="true">→</span>
                              </Link>
                            ) : (
                              <span className="text-xs font-medium text-slate-500 px-3 py-1.5 rounded-lg bg-slate-800/60">
                                Coming soon
                              </span>
                            )}
                          </div>
                        </div>
                      </Card>
                    );
                  })}
                </div>
              </section>
            );
          })}
        </div>
      )}
    </div>
  );
}
export default RoadmapPage;
