"""Technical indicators, implemented from their original published definitions.

Clean-room code: each function follows the author's public formula (cited in its docstring),
not any charting vendor's source. Every indicator is causal: the value at bar t uses only
bars up to and including t (`tests/test_indicators.py` checks this by truncation), so any of
them can feed a backtest signal without look-ahead.

Inputs are pandas Series aligned on one index. Functions that need highs and lows also
accept close-only data by passing the close for all three (true range then becomes the
absolute close-to-close change); say so when you use that approximation.
"""
import numpy as np
import pandas as pd

# ---------------------------------------------------------------- moving averages

def sma(x, n):
    """Simple moving average."""
    return x.rolling(n, min_periods=n).mean()


def ema(x, n):
    """Exponential moving average, alpha = 2 / (n + 1), seeded at the first value;
    the first n - 1 values are masked as warm-up."""
    return x.ewm(span=n, adjust=False, min_periods=n).mean()


def wma(x, n):
    """Linearly weighted moving average (weights 1..n, newest heaviest)."""
    w = np.arange(1, n + 1, dtype=float)
    return x.rolling(n, min_periods=n).apply(lambda v: np.dot(v, w) / w.sum(), raw=True)


def hma(x, n):
    """Hull moving average (Alan Hull, 2005): WMA(2*WMA(n/2) - WMA(n), sqrt(n))."""
    return wma(2.0 * wma(x, max(n // 2, 1)) - wma(x, n), max(int(round(np.sqrt(n))), 1))


def rma(x, n):
    """Wilder's smoothing (J. Welles Wilder, 1978): seeded with the SMA of the first n
    valid values, then rma_t = (rma_{t-1} * (n - 1) + x_t) / n."""
    v = x.to_numpy(dtype=float)
    out = np.full(v.shape, np.nan)
    valid = np.flatnonzero(~np.isnan(v))
    if len(valid) < n:
        return pd.Series(out, index=x.index)
    start = valid[0]
    seed = v[start:start + n]
    if np.isnan(seed).any():
        raise ValueError("rma needs n consecutive valid values to seed")
    out[start + n - 1] = seed.mean()
    for i in range(start + n, len(v)):
        out[i] = out[i - 1] if np.isnan(v[i]) else (out[i - 1] * (n - 1) + v[i]) / n
    return pd.Series(out, index=x.index)


def kama(x, n=10, fast=2, slow=30):
    """Kaufman adaptive moving average (Perry Kaufman, 1995). Efficiency ratio over n bars
    scales the smoothing between the fast and slow EMA constants."""
    v = x.to_numpy(dtype=float)
    out = np.full(v.shape, np.nan)
    fast_sc, slow_sc = 2.0 / (fast + 1), 2.0 / (slow + 1)
    change = (x - x.shift(n)).abs()
    volatility = x.diff().abs().rolling(n, min_periods=n).sum()
    er = (change / volatility).fillna(0.0).to_numpy()
    for i in range(n, len(v)):
        sc = (er[i] * (fast_sc - slow_sc) + slow_sc) ** 2
        prev = v[i - 1] if np.isnan(out[i - 1]) else out[i - 1]
        out[i] = prev + sc * (v[i] - prev)
    return pd.Series(out, index=x.index)

# ---------------------------------------------------------------- momentum and oscillators

def rsi(close, n=14):
    """Relative Strength Index (Wilder, 1978): 100 - 100 / (1 + RMA(gains) / RMA(losses)).
    100 when there are no losses; 50 when there is no movement at all."""
    d = close.diff()
    up, down = rma(d.clip(lower=0.0), n), rma((-d).clip(lower=0.0), n)
    out = 100.0 - 100.0 / (1.0 + up / down)
    out = out.mask((down == 0) & (up > 0), 100.0).mask((down == 0) & (up == 0), 50.0)
    return out.where(up.notna())


def macd(close, fast=12, slow=26, signal=9):
    """MACD (Gerald Appel, 1979): EMA(fast) - EMA(slow), its EMA(signal), and the histogram."""
    line = ema(close, fast) - ema(close, slow)
    sig = line.ewm(span=signal, adjust=False, min_periods=signal).mean()
    return pd.DataFrame({"macd": line, "signal": sig, "hist": line - sig})


def stochastic(high, low, close, n=14, smooth_k=3, d=3):
    """Stochastic oscillator (George Lane): %K = 100 (C - LL_n) / (HH_n - LL_n), smoothed;
    %D = SMA(%K, d)."""
    hh, ll = high.rolling(n, min_periods=n).max(), low.rolling(n, min_periods=n).min()
    raw = 100.0 * (close - ll) / (hh - ll).replace(0.0, np.nan)
    k = sma(raw, smooth_k) if smooth_k > 1 else raw
    return pd.DataFrame({"k": k, "d": sma(k, d)})


def stoch_rsi(close, n=14, rsi_n=14):
    """Stochastic RSI (Tushar Chande and Stanley Kroll, 1994), scaled 0..1."""
    r = rsi(close, rsi_n)
    lo, hi = r.rolling(n, min_periods=n).min(), r.rolling(n, min_periods=n).max()
    return (r - lo) / (hi - lo).replace(0.0, np.nan)


def williams_r(high, low, close, n=14):
    """Williams %R (Larry Williams): -100 (HH_n - C) / (HH_n - LL_n), from 0 (top) to -100."""
    hh, ll = high.rolling(n, min_periods=n).max(), low.rolling(n, min_periods=n).min()
    return -100.0 * (hh - close) / (hh - ll).replace(0.0, np.nan)


def cci(high, low, close, n=20):
    """Commodity Channel Index (Donald Lambert, 1980): (TP - SMA(TP)) / (0.015 * mean
    absolute deviation). Zero when the window has no dispersion."""
    tp = (high + low + close) / 3.0
    mean = sma(tp, n)
    mad = tp.rolling(n, min_periods=n).apply(lambda v: np.abs(v - v.mean()).mean(), raw=True)
    return ((tp - mean) / (0.015 * mad)).where(mad != 0, 0.0).where(mean.notna())


def roc(close, n=12):
    """Rate of change, percent."""
    return 100.0 * (close / close.shift(n) - 1.0)


def zscore(x, n=20):
    """Rolling z-score: (x - mean_n) / std_n."""
    return (x - sma(x, n)) / x.rolling(n, min_periods=n).std(ddof=0)


def linreg_slope(x, n=20):
    """Least-squares slope of the last n values per bar (units of x per bar)."""
    t = np.arange(n, dtype=float)
    t -= t.mean()
    denom = (t ** 2).sum()
    return x.rolling(n, min_periods=n).apply(lambda v: np.dot(t, v - v.mean()) / denom, raw=True)

# ---------------------------------------------------------------- volatility and bands

def true_range(high, low, close):
    """True range (Wilder): max(H - L, |H - C_prev|, |L - C_prev|). NaN on the first bar,
    which has no previous close."""
    prev = close.shift(1)
    tr = pd.concat([high - low, (high - prev).abs(), (low - prev).abs()], axis=1).max(axis=1)
    return tr.where(prev.notna())


def atr(high, low, close, n=14):
    """Average true range: Wilder's smoothing of the true range."""
    return rma(true_range(high, low, close), n)


def bollinger(close, n=20, k=2.0):
    """Bollinger Bands (John Bollinger): SMA(n) +/- k population standard deviations,
    with %b and bandwidth."""
    mid = sma(close, n)
    sd = close.rolling(n, min_periods=n).std(ddof=0)
    upper, lower = mid + k * sd, mid - k * sd
    width = upper - lower
    return pd.DataFrame({"mid": mid, "upper": upper, "lower": lower,
                         "pct_b": ((close - lower) / width.replace(0.0, np.nan)),
                         "bandwidth": width / mid})


def keltner(high, low, close, n=20, atr_n=10, k=2.0):
    """Keltner Channels, modern form (Linda Bradford Raschke): EMA(n) +/- k * ATR(atr_n).
    Chester Keltner's 1960 original used a 10-day SMA of typical price and average range."""
    mid = ema(close, n)
    a = atr(high, low, close, atr_n)
    return pd.DataFrame({"mid": mid, "upper": mid + k * a, "lower": mid - k * a})


def donchian(high, low, n=20, exclude_current=True):
    """Donchian channel (Richard Donchian): highest high and lowest low of n bars. With
    exclude_current (default) the channel at t covers bars t-n..t-1, so "close above the
    upper band" is a genuine breakout test rather than always false."""
    hh, ll = high.rolling(n, min_periods=n).max(), low.rolling(n, min_periods=n).min()
    if exclude_current:
        hh, ll = hh.shift(1), ll.shift(1)
    return pd.DataFrame({"upper": hh, "lower": ll, "mid": (hh + ll) / 2.0})


def squeeze(high, low, close, n=20, bb_k=2.0, kc_k=1.5):
    """Volatility squeeze (the Bollinger-inside-Keltner condition popularised by John
    Carter): True while both Bollinger Bands sit inside the Keltner Channel."""
    bb = bollinger(close, n, bb_k)
    kc = keltner(high, low, close, n, n, kc_k)
    on = (bb["lower"] > kc["lower"]) & (bb["upper"] < kc["upper"])
    return on.where(bb["mid"].notna() & kc["upper"].notna())


def realized_vol(close, n=20, periods_per_year=252):
    """Annualized close-to-close volatility (standard deviation of log returns)."""
    return np.log(close).diff().rolling(n, min_periods=n).std() * np.sqrt(periods_per_year)


def parkinson_vol(high, low, n=20, periods_per_year=252):
    """Parkinson (1980) range-based volatility, annualized."""
    hl = np.log(high / low) ** 2
    return np.sqrt(hl.rolling(n, min_periods=n).mean() / (4.0 * np.log(2.0)) * periods_per_year)


def garman_klass_vol(open_, high, low, close, n=20, periods_per_year=252):
    """Garman and Klass (1980) OHLC volatility, annualized."""
    term = 0.5 * np.log(high / low) ** 2 - (2.0 * np.log(2.0) - 1.0) * np.log(close / open_) ** 2
    return np.sqrt(term.rolling(n, min_periods=n).mean() * periods_per_year)

# ---------------------------------------------------------------- trend systems

def adx(high, low, close, n=14):
    """Directional Movement System (Wilder, 1978): +DI, -DI and ADX."""
    up, down = high.diff(), -low.diff()
    plus_dm = up.where((up > down) & (up > 0), 0.0).where(up.notna())
    minus_dm = down.where((down > up) & (down > 0), 0.0).where(down.notna())
    a = rma(true_range(high, low, close), n)
    plus_di = 100.0 * rma(plus_dm, n) / a
    minus_di = 100.0 * rma(minus_dm, n) / a
    total = (plus_di + minus_di).replace(0.0, np.nan)
    dx = (100.0 * (plus_di - minus_di).abs() / total).fillna(0.0).where(plus_di.notna())
    return pd.DataFrame({"plus_di": plus_di, "minus_di": minus_di, "adx": rma(dx, n)})


def supertrend(high, low, close, n=10, k=3.0):
    """SuperTrend (Olivier Seban): ATR bands around the bar midpoint that only tighten in
    the trend's direction. direction = +1 (line below price) or -1 (line above price);
    the trend flips when the close crosses the previous bar's opposite band."""
    a = atr(high, low, close, n).to_numpy()
    mid = ((high + low) / 2.0).to_numpy()
    c = close.to_numpy(dtype=float)
    basic_up, basic_dn = mid + k * a, mid - k * a
    up, dn = np.full(len(c), np.nan), np.full(len(c), np.nan)
    direction, line = np.full(len(c), np.nan), np.full(len(c), np.nan)
    for i in range(len(c)):
        if np.isnan(a[i]):
            continue
        if i == 0 or np.isnan(up[i - 1]):
            up[i], dn[i] = basic_up[i], basic_dn[i]
            direction[i] = 1.0 if c[i] >= mid[i] else -1.0
        else:
            up[i] = basic_up[i] if (basic_up[i] < up[i - 1] or c[i - 1] > up[i - 1]) else up[i - 1]
            dn[i] = basic_dn[i] if (basic_dn[i] > dn[i - 1] or c[i - 1] < dn[i - 1]) else dn[i - 1]
            if direction[i - 1] < 0 and c[i] > up[i - 1]:
                direction[i] = 1.0
            elif direction[i - 1] > 0 and c[i] < dn[i - 1]:
                direction[i] = -1.0
            else:
                direction[i] = direction[i - 1]
        line[i] = dn[i] if direction[i] > 0 else up[i]
    idx = close.index
    return pd.DataFrame({"line": line, "direction": direction, "upper": up, "lower": dn}, index=idx)


def psar(high, low, step=0.02, max_step=0.2):
    """Parabolic SAR (Wilder, 1978). Returns the stop level and trend (+1 up, -1 down)."""
    h, lo = high.to_numpy(dtype=float), low.to_numpy(dtype=float)
    n = len(h)
    sar, trend = np.full(n, np.nan), np.full(n, np.nan)
    if n < 2:
        return pd.DataFrame({"sar": sar, "trend": trend}, index=high.index)
    up = h[1] >= h[0]
    ep, af, s = (h[0], step, lo[0]) if up else (lo[0], step, h[0])
    for i in range(1, n):
        s = s + af * (ep - s)
        if up:
            s = min(s, lo[i - 1], lo[i - 2] if i >= 2 else lo[i - 1])
            if lo[i] < s:
                up, s, ep, af = False, ep, lo[i], step
            elif h[i] > ep:
                ep, af = h[i], min(af + step, max_step)
        else:
            s = max(s, h[i - 1], h[i - 2] if i >= 2 else h[i - 1])
            if h[i] > s:
                up, s, ep, af = True, ep, h[i], step
            elif lo[i] < ep:
                ep, af = lo[i], min(af + step, max_step)
        sar[i], trend[i] = s, 1.0 if up else -1.0
    return pd.DataFrame({"sar": sar, "trend": trend}, index=high.index)


def ichimoku(high, low, close, tenkan=9, kijun=26, span_b=52, displacement=26):
    """Ichimoku Kinko Hyo (Goichi Hosoda). Charts plot the spans `displacement` bars ahead
    and the lagging line behind; for signals this returns the values known at each bar:
    `span_a_now` / `span_b_now` are the cloud under today's bar (computed `displacement`
    bars ago), `span_a_lead` / `span_b_lead` are today's values that charts plot ahead, and
    `lag_momentum` is close minus the close `displacement` bars ago (the lagging line's
    comparison). Never shift a series backwards (negative shift): that leaks the future."""
    mid = lambda n: (high.rolling(n, min_periods=n).max() + low.rolling(n, min_periods=n).min()) / 2.0
    t, k = mid(tenkan), mid(kijun)
    a_lead, b_lead = (t + k) / 2.0, mid(span_b)
    return pd.DataFrame({"tenkan": t, "kijun": k, "span_a_lead": a_lead, "span_b_lead": b_lead,
                         "span_a_now": a_lead.shift(displacement), "span_b_now": b_lead.shift(displacement),
                         "lag_momentum": close - close.shift(displacement)})


def heikin_ashi(open_, high, low, close):
    """Heikin-Ashi candles: HA close = mean(OHLC); HA open = mean(previous HA open, previous
    HA close), seeded with (open + close) / 2."""
    ha_close = (open_ + high + low + close) / 4.0
    o = np.empty(len(close))
    o[0] = (open_.iloc[0] + close.iloc[0]) / 2.0
    hc = ha_close.to_numpy()
    for i in range(1, len(o)):
        o[i] = (o[i - 1] + hc[i - 1]) / 2.0
    ha_open = pd.Series(o, index=close.index)
    return pd.DataFrame({"open": ha_open, "high": pd.concat([high, ha_open, ha_close], axis=1).max(axis=1),
                         "low": pd.concat([low, ha_open, ha_close], axis=1).min(axis=1), "close": ha_close})

# ---------------------------------------------------------------- volume

def obv(close, volume):
    """On-Balance Volume (Joseph Granville, 1963): cumulative volume signed by the close's
    direction; starts at zero."""
    sign = np.sign(close.diff()).fillna(0.0)
    return (sign * volume).cumsum()


def mfi(high, low, close, volume, n=14):
    """Money Flow Index (Gene Quong and Avrum Soudack): a volume-weighted RSI of typical price."""
    tp = (high + low + close) / 3.0
    flow = tp * volume
    pos = flow.where(tp > tp.shift(1), 0.0).rolling(n, min_periods=n).sum()
    neg = flow.where(tp < tp.shift(1), 0.0).rolling(n, min_periods=n).sum()
    out = 100.0 - 100.0 / (1.0 + pos / neg)
    return out.mask((neg == 0) & (pos > 0), 100.0).mask((neg == 0) & (pos == 0), 50.0)


def cmf(high, low, close, volume, n=20):
    """Chaikin Money Flow (Marc Chaikin): sum of money-flow volume / sum of volume."""
    rng = (high - low).replace(0.0, np.nan)
    mfv = (((close - low) - (high - close)) / rng).fillna(0.0) * volume
    return mfv.rolling(n, min_periods=n).sum() / volume.rolling(n, min_periods=n).sum()


def vwap(high, low, close, volume, n=None, anchor=None):
    """Volume-weighted average price of the typical price: rolling over n bars, or
    cumulative from an anchor timestamp (anchored VWAP; NaN before the anchor)."""
    tp = (high + low + close) / 3.0
    if anchor is not None:
        after = tp.index >= pd.Timestamp(anchor)
        pv, v = (tp * volume).where(after).cumsum(), volume.where(after).cumsum()
        return (pv / v).where(after)
    if n is None:
        raise ValueError("give n for a rolling VWAP or anchor for an anchored one")
    return (tp * volume).rolling(n, min_periods=n).sum() / volume.rolling(n, min_periods=n).sum()


def volume_profile(close, volume, bins=24, value_area=0.70):
    """Volume by price over the window given: point of control (the busiest price bin) and
    the value area (the bins around it holding `value_area` of the volume). Uses closes as
    the traded price, a proxy when intraday data are unavailable."""
    hist, edges = np.histogram(close.to_numpy(dtype=float), bins=bins, weights=volume.to_numpy(dtype=float))
    centers = (edges[:-1] + edges[1:]) / 2.0
    poc = int(np.argmax(hist))
    lo = hi = poc
    total, inside = hist.sum(), hist[poc]
    while inside < value_area * total and (lo > 0 or hi < len(hist) - 1):
        left = hist[lo - 1] if lo > 0 else -1.0
        right = hist[hi + 1] if hi < len(hist) - 1 else -1.0
        if right >= left:
            hi += 1
            inside += hist[hi]
        else:
            lo -= 1
            inside += hist[lo]
    return {"poc": float(centers[poc]), "value_area_low": float(edges[lo]),
            "value_area_high": float(edges[hi + 1]), "bins": pd.Series(hist, index=centers)}

# ---------------------------------------------------------------- levels

def pivots(high, low, close):
    """Classic floor-trader pivots from the previous bar (so each level is known at t):
    P = (H + L + C) / 3, R1 = 2P - L, S1 = 2P - H, R2 = P + (H - L), S2 = P - (H - L)."""
    h, lo, c = high.shift(1), low.shift(1), close.shift(1)
    p = (h + lo + c) / 3.0
    return pd.DataFrame({"p": p, "r1": 2 * p - lo, "s1": 2 * p - h, "r2": p + (h - lo), "s2": p - (h - lo)})


def fib_levels(swing_low, swing_high, ratios=(0.0, 0.236, 0.382, 0.5, 0.618, 0.786, 1.0)):
    """Fibonacci retracement levels between a swing low and high (pullback levels from the high)."""
    span = swing_high - swing_low
    return {r: swing_high - r * span for r in ratios}
