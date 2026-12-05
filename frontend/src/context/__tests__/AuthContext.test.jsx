import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { AuthProvider, useAuth } from '../AuthContext';
import axiosClient from '../../services/api/axiosClient';

jest.mock('../../services/api/axiosClient', () => ({
  __esModule: true,
  default: {
    get: jest.fn(),
    post: jest.fn(),
  },
}));

function TestConsumer() {
  const { user, isLoading, isAuthenticated, login, logout } = useAuth();
  if (isLoading) return <div>Loading...</div>;
  return (
    <div>
      <span data-testid="auth-status">{isAuthenticated ? `User:${user.username}` : 'Guest'}</span>
      <button onClick={() => login({ username: 'alice', password: 'secret' })}>Login</button>
      <button onClick={() => logout()}>Logout</button>
    </div>
  );
}

describe('AuthContext', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  it('loads authenticated user on mount when /auth/me succeeds', async () => {
    axiosClient.get
      .mockResolvedValueOnce({ csrfToken: 'abc' })
      .mockResolvedValueOnce({ id: 1, username: 'alice', is_staff: false });

    render(
      <AuthProvider>
        <TestConsumer />
      </AuthProvider>
    );

    await waitFor(() => {
      expect(screen.getByTestId('auth-status')).toHaveTextContent('User:alice');
    });
  });

  it('falls back to unauthenticated guest when /auth/me fails', async () => {
    axiosClient.get
      .mockResolvedValueOnce({ csrfToken: 'abc' })
      .mockRejectedValueOnce(new Error('Unauthorized'));

    render(
      <AuthProvider>
        <TestConsumer />
      </AuthProvider>
    );

    await waitFor(() => {
      expect(screen.getByTestId('auth-status')).toHaveTextContent('Guest');
    });
  });

  it('updates user state on login and clears it on logout', async () => {
    const user = userEvent.setup();
    axiosClient.get
      .mockResolvedValueOnce({ csrfToken: 'abc' })
      .mockRejectedValueOnce(new Error('Unauthorized'));
    axiosClient.post
      .mockResolvedValueOnce({ user: { id: 2, username: 'bob' } })
      .mockResolvedValueOnce({});

    render(
      <AuthProvider>
        <TestConsumer />
      </AuthProvider>
    );

    await waitFor(() => {
      expect(screen.getByTestId('auth-status')).toHaveTextContent('Guest');
    });

    await user.click(screen.getByText('Login'));
    await waitFor(() => {
      expect(screen.getByTestId('auth-status')).toHaveTextContent('User:bob');
    });

    await user.click(screen.getByText('Logout'));
    await waitFor(() => {
      expect(screen.getByTestId('auth-status')).toHaveTextContent('Guest');
    });
  });
});

