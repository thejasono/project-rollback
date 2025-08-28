import { describe, it, expect } from 'vitest';
import { toDrawdown, toRolling, annualiseReturn, annualiseVol } from '../metrics.js';

describe('metrics utilities', () => {
  it('computes drawdown correctly', () => {
    const series = [
      { date: '1', value: 1 },
      { date: '2', value: 1.1 },
      { date: '3', value: 0.9 },
      { date: '4', value: 1.05 },
    ];
    const dd = toDrawdown(series);
    const values = dd.map(p => Number(p.value.toFixed(6)));
    expect(values).toEqual([0, 0, -0.181818, -0.045455]);
    const min = Math.min(...dd.map(p => p.value));
    expect(min).toBeCloseTo(-0.181818, 6);
  });

  it('handles rolling window edge cases', () => {
    const returns = [
      { date: '1', value: 0.01 },
      { date: '2', value: -0.02 },
    ];
    expect(toRolling(returns, 3)).toEqual([]);
  });

  it('computes rolling stats when window is met', () => {
    const returns = [
      { date: '1', value: 0.01 },
      { date: '2', value: 0.02 },
      { date: '3', value: -0.01 },
    ];
    const rolling = toRolling(returns, 2);
    expect(rolling).toHaveLength(2);
    const [first] = rolling;
    const mean = (0.01 + 0.02) / 2;
    const vol = Math.sqrt(((0.01 ** 2 + 0.02 ** 2) / 2) - mean ** 2);
    expect(first.returnAnn).toBeCloseTo(annualiseReturn(mean), 10);
    expect(first.volAnn).toBeCloseTo(annualiseVol(vol), 10);
  });
});
