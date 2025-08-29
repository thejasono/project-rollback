import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import PostSessionSurvey from '../PostSessionSurvey.jsx';

describe('PostSessionSurvey', () => {
  it('links to evaluation module', () => {
    render(<PostSessionSurvey />);
    const link = screen.getByRole('link', { name: /survey/i });
    expect(link).toHaveAttribute('href', '/evaluation');
  });
});
