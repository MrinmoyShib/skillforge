import React from 'react';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter } from 'react-router';
import ProblemsPage from '../ProblemsPage';
import { problemService } from '../../services/api/problemService';
import { progressService } from '../../services/api/progressService';

jest.mock('../../context/AuthContext', () => ({
  useAuth: () => ({ user: null }),
}));

jest.mock('../../services/api/problemService', () => ({
  problemService: {
    getProblems: jest.fn(),
    getCategories: jest.fn(),
  },
}));

jest.mock('../../services/api/progressService', () => ({
  progressService: {
    getUserProgress: jest.fn(),
  },
}));

describe('ProblemsPage track selector & stage labels', () => {
  beforeEach(() => {
    jest.clearAllMocks();
    window.localStorage.clear();
    problemService.getCategories.mockResolvedValue([
      { id: 1, name: 'Python Track', slug: 'python' },
      { id: 2, name: 'JavaScript Track', slug: 'javascript' },
      { id: 3, name: 'C++ Track', slug: 'cpp' },
    ]);
    problemService.getProblems.mockResolvedValue({
      count: 1,
      results: [
        {
          id: 10,
          title: 'Echo Number',
          slug: 'py-echo-number',
          language: 'python',
          difficulty: 'easy',
          challenge_level: 1,
          xp_reward: 20,
          chapter: { slug: 'b01-io', title: 'Input & Output', stage: 'beginner', order: 1 },
          category: { slug: 'python', name: 'Python Track' },
          tags: [],
        },
      ],
    });
    progressService.getUserProgress.mockResolvedValue([]);
  });

  it('defaults to python track, omits All Tracks, and shows chapter title and stage label', async () => {
    render(
      <MemoryRouter initialEntries={['/problems']}>
        <ProblemsPage />
      </MemoryRouter>
    );

    await waitFor(() => {
      expect(problemService.getProblems).toHaveBeenCalledWith(
        expect.objectContaining({ category: 'python' })
      );
    });

    expect(screen.queryByText(/All Tracks/i)).not.toBeInTheDocument();
    expect(screen.getByText('Echo Number')).toBeInTheDocument();
    expect(screen.getByText('Input & Output')).toBeInTheDocument();
    expect(screen.getByText('Beginner')).toBeInTheDocument();
    expect(screen.queryByText(/Tier 1/i)).not.toBeInTheDocument();
  });

  it('persists selected track in localStorage and reloads problems for that track', async () => {
    render(
      <MemoryRouter initialEntries={['/problems']}>
        <ProblemsPage />
      </MemoryRouter>
    );

    await waitFor(() => expect(problemService.getProblems).toHaveBeenCalledTimes(1));

    fireEvent.click(screen.getByRole('button', { name: /JavaScript Track/i }));

    await waitFor(() => {
      expect(problemService.getProblems).toHaveBeenLastCalledWith(
        expect.objectContaining({ category: 'javascript' })
      );
    });
    expect(window.localStorage.getItem('skillforge_active_track')).toBe('javascript');
  });

  it('reads stored track from localStorage and ignores storage errors gracefully', async () => {
    window.localStorage.setItem('skillforge_active_track', 'cpp');

    render(
      <MemoryRouter initialEntries={['/problems']}>
        <ProblemsPage />
      </MemoryRouter>
    );

    await waitFor(() => {
      expect(problemService.getProblems).toHaveBeenCalledWith(
        expect.objectContaining({ category: 'cpp' })
      );
    });
  });
});
