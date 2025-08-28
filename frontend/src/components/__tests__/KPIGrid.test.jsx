import { render, screen } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import KPIGrid from '../KPIGrid.jsx';

vi.mock('bootstrap', () => ({
  Tooltip: class {
    dispose() {}
  },
}));

describe('KPIGrid', () => {
  const data = {
    before: {
      returnAnn: 0.074,
      volAnn: 0.1,
      sharpe: 0.7,
      maxDrawdown: -0.12,
      assetCount: 10,
    },
    after: {
      returnAnn: 0.081,
      volAnn: 0.09,
      sharpe: 0.85,
      maxDrawdown: -0.1,
      assetCount: 12,
    },
  };

  it('renders formatted values', () => {
    render(<KPIGrid data={data} />);
    expect(screen.getByText('7.4%')).toBeInTheDocument();
    expect(screen.getByText('10.0%')).toBeInTheDocument();
    expect(screen.getByText('0.70')).toBeInTheDocument();
    expect(screen.getByText('-12.0%')).toBeInTheDocument();
    expect(screen.getByText('10')).toBeInTheDocument();
  });

  it('matches snapshot', () => {
    const { container } = render(<KPIGrid data={data} />);
    expect(container.firstChild).toMatchSnapshot();
  });
});
