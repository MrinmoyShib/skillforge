import React from 'react';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { HelpVideosButton, formatTimestamp } from '../HelpVideosButton';

jest.mock('../../../services/api/problemService', () => ({
  problemService: {
    reportBrokenVideo: jest.fn(),
  },
}));

describe('HelpVideosButton', () => {
  it('formats seconds into m:ss timestamps', () => {
    expect(formatTimestamp(0)).toBe('0:00');
    expect(formatTimestamp(90)).toBe('1:30');
    expect(formatTimestamp(272)).toBe('4:32');
  });

  it('renders nothing when videos list is empty', () => {
    const { container } = render(<HelpVideosButton videos={[]} />);
    expect(container.firstChild).toBeNull();
  });

  it('opens modal with video metadata, formatted timestamp, safe external link, and report callback', async () => {
    const reportMock = jest.fn().mockResolvedValue({ id: 7, report_count: 1 });
    const videos = [
      {
        id: 7,
        title: 'Python Loops Explained',
        channel_name: 'Code Academy',
        watch_url: 'https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=272s',
        start_seconds: 272,
        end_seconds: null,
        language: 'python',
      },
    ];

    render(<HelpVideosButton videos={videos} canReport onReportVideo={reportMock} />);

    const trigger = screen.getByRole('button', { name: /Need help\?/i });
    fireEvent.click(trigger);

    expect(
      screen.getByText('Try the problem first. These lessons cover the topic.')
    ).toBeInTheDocument();
    expect(screen.getByText('Python Loops Explained')).toBeInTheDocument();
    expect(screen.getByText('Video by Code Academy')).toBeInTheDocument();
    expect(screen.getByText(/4:32/)).toBeInTheDocument();

    const ytLink = screen.getByRole('link', { name: /Watch on YouTube/i });
    expect(ytLink).toHaveAttribute(
      'href',
      'https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=272s'
    );
    expect(ytLink).toHaveAttribute('target', '_blank');
    expect(ytLink).toHaveAttribute('rel', 'noopener noreferrer');

    fireEvent.click(screen.getByRole('button', { name: /Report broken link/i }));
    await waitFor(() => {
      expect(reportMock).toHaveBeenCalledWith(7);
      expect(screen.getByText('Reported broken link')).toBeInTheDocument();
    });
  });
});
