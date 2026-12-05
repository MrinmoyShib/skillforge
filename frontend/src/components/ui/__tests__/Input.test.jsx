import React from 'react';
import { render, screen } from '@testing-library/react';
import { Input } from '../Input';

describe('Input', () => {
  it('associates label with input using accessible id', () => {
    render(<Input label="Username" placeholder="Enter username" />);
    const input = screen.getByLabelText(/username/i);
    expect(input).toBeInTheDocument();
    expect(input).toHaveAttribute('placeholder', 'Enter username');
  });

  it('renders error message and sets aria-invalid', () => {
    render(<Input label="Email" error="Invalid email address" />);
    const input = screen.getByLabelText(/email/i);
    expect(input).toHaveAttribute('aria-invalid', 'true');
    expect(screen.getByText('Invalid email address')).toBeInTheDocument();
  });

  it('renders left and right adornments when provided', () => {
    render(
      <Input
        label="Search"
        leftElement={<span data-testid="search-icon">🔍</span>}
        rightElement={<button type="button">Clear</button>}
      />
    );
    expect(screen.getByTestId('search-icon')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /clear/i })).toBeInTheDocument();
  });
});

