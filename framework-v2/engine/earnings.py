"""Earnings tools. Two facts we can measure; we do not predict the next print.

1. Surprise score: how far this quarter's EPS beat the same quarter last year, in units of
   how much that gap usually moves (Bernard & Thomas, 1989: "seasonal random walk" surprise).
   Stocks with large positive scores have tended to keep drifting up for weeks after the
   report. The effect has shrunk since the 1990s; treat it as a tilt, not a signal to bet on.
2. Implied move: what the options market already prices for the earnings day.
   Edge exists only if you have evidence the move or direction will differ from that.
"""
import statistics


def surprise_score(eps_by_quarter):
    """eps_by_quarter: oldest first, at least 8 quarters. Returns the latest quarter's score."""
    if len(eps_by_quarter) < 8:
        raise ValueError("need at least 8 quarters of EPS")
    gaps = [eps_by_quarter[i] - eps_by_quarter[i - 4] for i in range(4, len(eps_by_quarter))]
    history = gaps[:-1]
    spread = statistics.stdev(history) if len(history) > 1 else 0.0
    if spread == 0:
        return 0.0
    return gaps[-1] / spread


def implied_move(stock_price, call_price, put_price):
    """Expected size of the earnings-day move, from the at-the-money call + put (a straddle).

    0.8 x straddle / price is a standard approximation of the expected absolute move.
    """
    if stock_price <= 0:
        raise ValueError("price must be positive")
    return 0.8 * (call_price + put_price) / stock_price
