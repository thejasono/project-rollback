import { render, screen } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import RollingMetricsChart from '../RollingMetricsChart.jsx';

vi.mock('react-chartjs-2', () => ({
  Line: ({ data }) => <pre data-testid="chart-data">{JSON.stringify(data)}</pre>,
}));

describe('RollingMetricsChart', () => {
  const series = {
    before: [
      { date: '1', value: 1 },
      { date: '2', value: 1.01 },
      { date: '3', value: 1.02 },
      { date: '4', value: 1.03 },
    ],
    after: [
      { date: '1', value: 1 },
      { date: '2', value: 1.02 },
      { date: '3', value: 1.03 },
      { date: '4', value: 1.04 },
    ],
  };

  it('updates when window changes', () => {
    const { rerender } = render(
      <RollingMetricsChart beforeAfter={series} window={2} />
    );
    let chart = JSON.parse(screen.getByTestId('chart-data').textContent);
    expect(chart.labels.length).toBe(2);
    rerender(<RollingMetricsChart beforeAfter={series} window={3} />);
    chart = JSON.parse(screen.getByTestId('chart-data').textContent);
    expect(chart.labels.length).toBe(1);
  });

  it('matches snapshot', () => {
    const { container } = render(
      <RollingMetricsChart beforeAfter={series} window={2} />
    );
    expect(container.firstChild).toMatchSnapshot();
  });
});
