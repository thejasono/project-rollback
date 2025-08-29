import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import PostSessionSurvey from '../PostSessionSurvey.jsx';

describe('PostSessionSurvey', () => {
  it('links to evaluation README', () => {
    render(<PostSessionSurvey />);
    const link = screen.getByRole('link', { name: /3-question survey/i });
    expect(link).toHaveAttribute('href', '/evaluation/README.md');
  });
});
