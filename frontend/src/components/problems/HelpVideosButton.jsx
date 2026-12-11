import React, { useState } from 'react';
import { Modal } from '../ui';
import { problemService } from '../../services/api/problemService';

export function formatTimestamp(seconds) {
  const total = Math.max(0, Math.floor(Number(seconds) || 0));
  const mins = Math.floor(total / 60);
  const secs = total % 60;
  return `${mins}:${String(secs).padStart(2, '0')}`;
}

export function HelpVideosButton({ videos = [], canReport = false, onReportVideo }) {
  const [open, setOpen] = useState(false);
  const [reportedIds, setReportedIds] = useState({});
  const [reportingId, setReportingId] = useState(null);

  if (!Array.isArray(videos) || videos.length === 0) {
    return null;
  }

  const handleReport = async (videoId) => {
    if (reportingId === videoId || reportedIds[videoId]) return;
    setReportingId(videoId);
    try {
      if (onReportVideo) {
        await onReportVideo(videoId);
      } else {
        await problemService.reportBrokenVideo(videoId);
      }
      setReportedIds((prev) => ({ ...prev, [videoId]: true }));
    } catch {
      // Fail silently in UI; backend throttles or rejects gracefully
    } finally {
      setReportingId(null);
    }
  };

  return (
    <>
      <button
        type="button"
        onClick={() => setOpen(true)}
        className="px-3 py-1.5 rounded-lg bg-amber-500/15 hover:bg-amber-500/25 border border-amber-500/40 text-xs font-semibold text-amber-300 transition flex items-center gap-1.5"
      >
        <span aria-hidden="true">🎬</span>
        <span>Need help?</span>
      </button>

      <Modal
        isOpen={open}
        onClose={() => setOpen(false)}
        title="Chapter Video Lessons"
        maxWidth="max-w-xl"
      >
        <div className="space-y-4">
          <p className="text-sm text-slate-300">
            Try the problem first. These lessons cover the topic.
          </p>

          <div className="space-y-3">
            {videos.map((video) => {
              const startText = formatTimestamp(video.start_seconds);
              const endText =
                video.end_seconds != null ? ` - ${formatTimestamp(video.end_seconds)}` : '';
              const isReported = Boolean(reportedIds[video.id]);

              return (
                <div
                  key={video.id}
                  className="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-2"
                >
                  <div className="flex flex-col sm:flex-row sm:items-start justify-between gap-2">
                    <div className="space-y-1">
                      <h3 className="text-sm font-semibold text-slate-100">{video.title}</h3>
                      <div className="flex flex-wrap items-center gap-2 text-xs text-slate-400">
                        {video.channel_name && <span>Video by {video.channel_name}</span>}
                        <span className="font-mono px-2 py-0.5 rounded bg-slate-800 text-cyan-300 border border-slate-700">
                          Starts at {startText}
                          {endText}
                        </span>
                      </div>
                    </div>

                    <a
                      href={video.watch_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center justify-center gap-1.5 px-3 py-1.5 rounded-lg bg-rose-600 hover:bg-rose-500 text-white text-xs font-semibold transition shrink-0"
                    >
                      Watch on YouTube
                    </a>
                  </div>

                  {canReport && (
                    <div className="pt-1 flex justify-end">
                      <button
                        type="button"
                        disabled={isReported || reportingId === video.id}
                        onClick={() => handleReport(video.id)}
                        className="text-[11px] text-slate-400 hover:text-amber-300 disabled:text-emerald-400 underline transition-colors"
                      >
                        {isReported ? 'Reported broken link' : 'Report broken link'}
                      </button>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      </Modal>
    </>
  );
}

export default HelpVideosButton;
