import { render, screen } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import DrawdownChart from '../DrawdownChart.jsx';
import KPIGrid from '../KPIGrid.jsx';
import { toDrawdown } from '../../utils/metrics.js';

vi.mock('react-chartjs-2', () => ({
  Line: ({ data }) => <pre data-testid="chart-data">{JSON.stringify(data)}</pre>,
}));

vi.mock('bootstrap', () => ({
  Tooltip: class {
    dispose() {}
  },
}));

describe('DrawdownChart', () => {
  const series = {
    before: [],
    after: [
      { date: '1', value: 1 },
      { date: '2', value: 1.1 },
      { date: '3', value: 0.9 },
      { date: '4', value: 0.95 },
    ],
  };

  it('min drawdown matches KPI grid within tolerance', () => {
    const dd = toDrawdown(series.after);
    const minDD = Math.min(...dd.map((p) => p.value));
    const metrics = { before: {}, after: { maxDrawdown: minDD } };
    render(
      <>
        <KPIGrid data={metrics} />
        <DrawdownChart beforeAfter={series} />
      </>
    );
    const chart = JSON.parse(screen.getByTestId('chart-data').textContent);
    const afterDataset = chart.datasets.find((d) => d.label === 'After');
    const chartMin = Math.min(...afterDataset.data);
    expect(minDD).toBeCloseTo(chartMin, 3);
  });
});
