import yfinance
import requests
import math
from collections import defaultdict

def detect_arbitrage(rates, fee=0.0):
    """
    Detect a single arbitrage cycle using Bellman–Ford on -log(exchange_rate).
    rates: dict mapping (base, quote) -> rate for converting base -> quote
    fee:   proportional fee per trade (e.g., 0.001 for 0.1%)
    Returns: (cycle_nodes, gain_factor) or (None, None) if no cycle found.
    """
    # Build node set
    nodes = set()
    for u, v in rates:
        nodes.add(u); nodes.add(v)
    nodes = list(nodes)
    idx = {n:i for i, n in enumerate(nodes)}
    n = len(nodes)

    # Build weighted edges: w = -log(rate * (1 - fee))
    edges = []
    for (u, v), r in rates.items():
        eff = r * (1.0 - fee)
        if eff <= 0:
            continue
        w = -math.log(eff)
        edges.append((idx[u], idx[v], w))

    # Add a super-source connected to all nodes with 0-weight edges
    super_source = n
    for i in range(n):
        edges.append((super_source, i, 0.0))

    # Bellman–Ford
    dist = [0.0]*(n+1)
    parent = [-1]*(n+1)

    x = -1  # will store a vertex updated on nth relaxation if a negative cycle exists
    for _ in range(n):
        x = -1
        for u, v, w in edges:
            if dist[u] + w < dist[v] - 1e-15:  # small epsilon for float noise
                dist[v] = dist[u] + w
                parent[v] = u
                x = v
        if x == -1:
            break  # no updates: no negative cycles

    if x == -1:
        return None, None  # no cycle

    # Recover a vertex guaranteed to be in a negative cycle
    for _ in range(n):
        x = parent[x]

    # Unroll the cycle
    cycle = []
    cur = x
    while True:
        cycle.append(cur)
        cur = parent[cur]
        if cur == x or cur == -1:
            cycle.append(cur)
            break

    if cycle[-1] == -1:  # shouldn't happen in well-formed data
        return None, None

    # The cycle is in reverse order in terms of parents; reverse and map to labels
    cycle_nodes_idx = list(reversed(cycle[:-1]))
    cycle_nodes = [nodes[i] for i in cycle_nodes_idx]
    # Make it a loop visually: repeat the start at the end
    cycle_nodes.append(cycle_nodes[0])

    # Compute gain factor by multiplying actual rates along the cycle
    gain = 1.0
    for i in range(len(cycle_nodes)-1):
        u, v = cycle_nodes[i], cycle_nodes[i+1]
        r = rates[(u, v)]
        gain *= r * (1.0 - fee)

    return cycle_nodes, gain


def simulate(start_amount, cycle_nodes, rates, fee=0.0):
    amt = start_amount
    legs = []
    for i in range(len(cycle_nodes)-1):
        u, v = cycle_nodes[i], cycle_nodes[i+1]
        rate = rates[(u, v)]
        eff_rate = rate * (1.0 - fee)
        next_amt = amt * eff_rate
        legs.append((u, v, rate, eff_rate, amt, next_amt))
        amt = next_amt
    return amt, legs


if __name__ == "__main__":
    # Example market (intentionally includes a small triangular arbitrage)
    rates = {
        ("USD", "EUR"): 0.92,
        ("EUR", "GBP"): 0.86,
        ("GBP", "USD"): 1.30,
        ("USD", "JPY"): 150.0,
        ("JPY", "USD"): 0.0067,
        # Add more pairs as needed; directed edges are allowed to be asymmetric
    }

    fee = 0.000  # set e.g. 0.001 for 0.1% fee per trade
    cycle, gain = detect_arbitrage(rates, fee=fee)

    if cycle is None:
        print("No arbitrage cycle detected.")
    else:
        print("Arbitrage cycle found:", " -> ".join(cycle))
        print(f"Gain factor over the cycle: {gain:.6f} (profit: {(gain-1)*100:.3f}%)")

        # Simulate starting with, say, 1000 units of the first currency
        start_ccy = cycle[0]
        start_amount = 1000.0
        end_amount, legs = simulate(start_amount, cycle, rates, fee=fee)

        print(f"\nSimulating {start_amount:.2f} {start_ccy}:")
        for (u, v, rate, eff_rate, before, after) in legs:
            print(f"{before:.4f} {u} -> {v} @ rate {rate:.6f} (effective {eff_rate:.6f}) = {after:.4f} {v}")
        print(f"\nEnd amount: {end_amount:.4f} {cycle[0]} "
              f"(net change: {end_amount - start_amount:+.4f} {cycle[0]})")
