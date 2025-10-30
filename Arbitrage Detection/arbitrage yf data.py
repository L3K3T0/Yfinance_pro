import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import yfinance as yf
import math
'''
gbusd = yf.Ticker('GBPUSD=X')
gbeur = yf.Ticker('GBPEUR=X')
usdyen = yf.Ticker('JPY=X')
btcusd = yf.Ticker('BTC-USD')
btcgbp = yf.Ticker('BTC-GBP')
'''
stockList = ['GBPUSD=X','GBPEUR=X','JPY=X','BTC-USD','BTC-GBP']
stockPrices = [] # gonna be a list of dataframes 
for stock in stockList:
    stockPrices.append(yf.Ticker(stock).history(period = "1y").Open)

# ---- Step 1. Combine into one DataFrame ----
df = pd.concat(stockPrices, axis=1) #we join the series together into a dataframe, alinging rows by date
df.columns = stockList
df = df.dropna(axis = 0) #remove any row when EITHER of the tickers are missing data
print("Aligned prices:\n", df.head())

# ---- Step 2. Arbitrage detection helpers ----
'''
Find one negative-weight cycle in the directed graph using Belmond-Ford
A negative cycle on(-log(rate)) weights corresponds to an arbitrage (product of rates > 1)
'''
def bellman_ford(nodes, edges, eps=1e-15): 
    """Return one negative cycle as list of nodes or None."""
    idx = {n:i for i,n in enumerate(nodes)}
    n = len(nodes)
    dist = [0.0]*(n+1)
    parent = [-1]*(n+1)
    aug_edges = edges + [(n, i, 0.0) for i in range(n)]
    x = -1
    for _ in range(n):
        x = -1
        for u,v,w in aug_edges:
            if dist[u] + w < dist[v] - eps:
                dist[v] = dist[u] + w
                parent[v] = u
                x = v
        if x == -1:
            break
    if x == -1:
        return None
    for _ in range(n):
        x = parent[x]
    cycle=[]
    cur=x
    while True:
        cycle.append(cur)
        cur = parent[cur]
        if cur==x or cur==-1:
            cycle.append(cur)
            break
    if cur==-1: return None
    cycle_idx = list(reversed(cycle[:-1]))
    return [nodes[i] for i in cycle_idx] + [nodes[cycle_idx[0]]]

def detect_arbitrage(rates):
    """rates: dict (u,v)->rate"""
    nodes = sorted(set([u for u,v in rates] + [v for u,v in rates]))
    idx = {n:i for i,n in enumerate(nodes)}
    edges=[]
    for (u,v),r in rates.items():
        if r<=0: continue
        w = -math.log(r)
        edges.append((idx[u], idx[v], w))
    cyc = bellman_ford(nodes, edges)
    if not cyc: return None, None
    gain=1.0
    for i in range(len(cyc)-1):
        u,v=cyc[i],cyc[i+1]
        gain *= rates[(u,v)]
    return cyc, gain

# ---- Step 3. Symbol → currencies mapping ----
symbols_map = {
    'GBPUSD=X': ('GBP','USD'),
    'GBPEUR=X': ('GBP','EUR'),
    'JPY=X':    ('USD','JPY'),
    'BTC-USD':  ('BTC','USD'),
    'BTC-GBP':  ('BTC','GBP')
}

# ---- Step 4. Scan for arbitrage ----
results=[]
for dt,row in df.iterrows():
    rates={}
    for sym,(base,quote) in symbols_map.items():
        price=float(row[sym])
        if price<=0: continue
        rates[(base,quote)] = price
        rates[(quote,base)] = 1.0/price
    cyc,gain=detect_arbitrage(rates)
    if cyc and gain>1.001:   # >0.1% profit
        results.append((dt.date(),cyc,gain))

# ---- Step 5. Print results ----
if results:
    for date,cyc,gain in results[:]:
        print(f"{date}: {' -> '.join(cyc)} | Gain={gain:.4f} ({(gain-1)*100:.2f}%)")
    print(len(results))
else:
    print("No arbitrage cycles above threshold.")

