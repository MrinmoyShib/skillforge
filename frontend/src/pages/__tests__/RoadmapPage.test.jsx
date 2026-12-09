import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter, Route, Routes } from 'react-router';
import { RoadmapPage } from '../RoadmapPage';
import { problemService } from '../../services/api/problemService';

jest.mock('../../services/api/problemService', () => ({
  problemService: {
    getChapters: jest.fn(),
  },
}));

describe('RoadmapPage', () => {
  beforeEach(() => {
    jest.clearAllMocks();
    window.localStorage.clear();
  });

  it('renders chapters grouped by stage with progress bars and Continue links', async () => {
    problemService.getChapters.mockResolvedValue([
      {
        slug: 'b01-io',
        title: 'Input and Output Basics',
        stage: 'beginner',
        order: 1,
        summary: 'Read numbers and text cleanly.',
        total: 5,
        first_problem_slug: 'py-hello',
        solved: 2,
        first_unsolved_problem_slug: 'py-add-two',
      },
      {
        slug: 'i01-maps',
        title: 'Hash Maps',
        stage: 'intermediate',
        order: 11,
        summary: 'Fast lookups with dictionaries.',
        total: 5,
        first_problem_slug: 'py-freq',
        solved: 0,
        first_unsolved_problem_slug: 'py-freq',
      },
      {
        slug: 'e01-dp',
        title: 'Dynamic Programming',
        stage: 'expert',
        order: 21,
        summary: 'Optimize overlapping subproblems.',
        total: 5,
        first_problem_slug: 'py-fib-dp',
        solved: 5,
        first_unsolved_problem_slug: null,
      },
    ]);

    render(
      <MemoryRouter initialEntries={['/learn/python']}>
        <Routes>
          <Route path="/learn/:track" element={<RoadmapPage />} />
        </Routes>
      </MemoryRouter>
    );

    await waitFor(() => {
      expect(problemService.getChapters).toHaveBeenCalledWith('python');
    });

    expect(await screen.findByRole('heading', { name: 'Beginner' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Intermediate' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Expert' })).toBeInTheDocument();

    expect(screen.getByText('Input and Output Basics')).toBeInTheDocument();
    expect(screen.getByText('2 / 5')).toBeInTheDocument();
    expect(screen.getByText('7 / 15 challenges solved')).toBeInTheDocument();

    const continueLinks = screen.getAllByRole('link', { name: /Continue/i });
    expect(continueLinks[0]).toHaveAttribute('href', '/problems/py-add-two');

    const reviewLink = screen.getByRole('link', { name: /Review/i });
    expect(reviewLink).toHaveAttribute('href', '/problems/py-fib-dp');

    expect(screen.getByRole('link', { name: /Input & Output Guide/i })).toHaveAttribute(
      'href',
      '/guide/input-output'
    );
  });
});
