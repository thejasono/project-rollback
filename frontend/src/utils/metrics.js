export function annualiseReturn(mean) {
  return mean * 252;
}

export function annualiseVol(stdev) {
  return stdev * Math.sqrt(252);
}

export function toReturns(series = [], method = "simple") {
  const res = [];
  for (let i = 1; i < series.length; i++) {
    const prev = Number(series[i - 1].value);
    const curr = Number(series[i].value);
    if (!isFinite(prev) || !isFinite(curr) || prev === 0) continue;
    const value =
      method === "log" ? Math.log(curr / prev) : curr / prev - 1;
    res.push({ date: series[i].date, value });
  }
  return res;
}

export function toRolling(returns = [], window = 63) {
  if (!Array.isArray(returns) || returns.length < window) return [];
  const result = [];
  let sum = 0;
  let sumSq = 0;
  for (let i = 0; i < returns.length; i++) {
    const r = Number(returns[i].value);
    if (!isFinite(r)) continue;
    sum += r;
    sumSq += r * r;
    if (i >= window) {
      const old = Number(returns[i - window].value);
      sum -= old;
      sumSq -= old * old;
    }
    if (i >= window - 1) {
      const mean = sum / window;
      const variance = sumSq / window - mean * mean;
      const vol = Math.sqrt(Math.max(variance, 0));
      result.push({
        date: returns[i].date,
        returnAnn: annualiseReturn(mean),
        volAnn: annualiseVol(vol),
      });
    }
  }
  return result;
}

export function toDrawdown(series = []) {
  let peak = -Infinity;
  const res = [];
  for (const p of series) {
    const v = Number(p.value);
    if (!isFinite(v)) continue;
    peak = Math.max(peak, v);
    res.push({ date: p.date, value: v / peak - 1 });
  }
  return res;
}
