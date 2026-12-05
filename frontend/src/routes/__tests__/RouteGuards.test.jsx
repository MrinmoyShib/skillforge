import React from 'react';
import { render, screen } from '@testing-library/react';
import { MemoryRouter, Routes, Route } from 'react-router';
import ProtectedRoute from '../ProtectedRoute';
import AdminRoute from '../AdminRoute';
import { useAuth } from '../../context/AuthContext';

jest.mock('../../context/AuthContext', () => ({
  useAuth: jest.fn(),
}));

describe('Route Guards', () => {
  afterEach(() => {
    jest.clearAllMocks();
  });

  describe('ProtectedRoute', () => {
    it('redirects unauthenticated users to /login', () => {
      useAuth.mockReturnValue({ user: null, isLoading: false });

      render(
        <MemoryRouter initialEntries={['/dashboard']}>
          <Routes>
            <Route path="/login" element={<div>Login Page</div>} />
            <Route
              path="/dashboard"
              element={
                <ProtectedRoute>
                  <div>Dashboard Content</div>
                </ProtectedRoute>
              }
            />
          </Routes>
        </MemoryRouter>
      );

      expect(screen.getByText('Login Page')).toBeInTheDocument();
    });

    it('renders children for authenticated users', () => {
      useAuth.mockReturnValue({ user: { username: 'alice' }, isLoading: false });

      render(
        <MemoryRouter initialEntries={['/dashboard']}>
          <Routes>
            <Route
              path="/dashboard"
              element={
                <ProtectedRoute>
                  <div>Dashboard Content</div>
                </ProtectedRoute>
              }
            />
          </Routes>
        </MemoryRouter>
      );

      expect(screen.getByText('Dashboard Content')).toBeInTheDocument();
    });
  });

  describe('AdminRoute', () => {
    it('shows Access Denied for non-staff users', () => {
      useAuth.mockReturnValue({ user: { username: 'alice', is_staff: false }, isLoading: false });

      render(
        <MemoryRouter initialEntries={['/admin']}>
          <Routes>
            <Route
              path="/admin"
              element={
                <AdminRoute>
                  <div>Admin Console</div>
                </AdminRoute>
              }
            />
          </Routes>
        </MemoryRouter>
      );

      expect(screen.getByText('Access Denied')).toBeInTheDocument();
      expect(screen.queryByText('Admin Console')).not.toBeInTheDocument();
    });

    it('renders children for staff users', () => {
      useAuth.mockReturnValue({ user: { username: 'root', is_staff: true }, isLoading: false });

      render(
        <MemoryRouter initialEntries={['/admin']}>
          <Routes>
            <Route
              path="/admin"
              element={
                <AdminRoute>
                  <div>Admin Console</div>
                </AdminRoute>
              }
            />
          </Routes>
        </MemoryRouter>
      );

      expect(screen.getByText('Admin Console')).toBeInTheDocument();
    });
  });
});

