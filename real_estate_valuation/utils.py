"""Numeric and formatting helpers (stdlib only)."""
import math, statistics

def clamp(v, lo, hi): return max(lo, min(hi, v))
def mean(xs): return statistics.fmean(xs) if xs else 0.0
def median(xs): return statistics.median(xs) if xs else 0.0
def stdev(xs): return statistics.pstdev(xs) if len(xs) > 1 else 0.0
def percentile(xs, p):
    if not xs: return 0.0
    s = sorted(xs); 
    if len(s) == 1: return float(s[0])
    k = clamp(p, 0, 100) / 100 * (len(s) - 1)
    f, c = math.floor(k), math.ceil(k)
    if f == c: return float(s[int(k)])
    return s[f] * (c - k) + s[c] * (k - f)
def round_currency(v): return round(float(v) + 1e-9, 2)
def format_currency(v): return f"${v:,.2f}"
def format_percent(v, digits=2): return f"{v*100:.{digits}f}%"
def safe_div(a, b, default=0.0): return a / b if b else default
def weighted_average(values, weights):
    total = sum(weights)
    return sum(v*w for v, w in zip(values, weights)) / total if total else 0.0
def cagr(start, end, years):
    if start <= 0 or end <= 0 or years <= 0: return 0.0
    return (end / start) ** (1 / years) - 1
def linear_regression(xs, ys):
    """Return (slope, intercept, r_squared)."""
    if len(xs) != len(ys) or len(xs) < 2: return (0.0, mean(ys), 0.0)
    mx, my = mean(xs), mean(ys)
    num = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
    den = sum((x-mx)**2 for x in xs)
    slope = num / den if den else 0.0
    intercept = my - slope * mx
    ss_tot = sum((y-my)**2 for y in ys)
    ss_res = sum((y-(slope*x+intercept))**2 for x, y in zip(xs, ys))
    r2 = 1 - ss_res/ss_tot if ss_tot else 0.0
    return (slope, intercept, r2)
def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2-lat1); dl = math.radians(lon2-lon1)
    a = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2 * r * math.asin(math.sqrt(a))
