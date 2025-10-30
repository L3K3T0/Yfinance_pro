import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime as dt
from pandas_datareader import data as pdr
import yfinance as yf
import math as math

def get_data(stock,start,end):
    stockData = yf.Ticker(stock).history(start = start, end = end).Close
    returns = stockData.pct_change()
    meanReturns = returns.mean()
    covMatrix = returns.cov()
    return meanReturns, covMatrix
today = dt.now().date().strftime("%Y-%m-%d") #gets the current time -> date -> converts it into the string format yfinance uses

stockList = ['jpm']#,'bcs','mbwm']
df = pd.DataFrame() # creates an empty dataframe
for stock in stockList:
    df[stock] = yf.Ticker(stock).history(start = '1991-01-01', end = '2007-01-01').Close
print(len(df))
#returns = df.pct_change()
returns = pd.DataFrame()
i = 0
for row in df[stock]:
    if i != 0:
        periodicDailyReturns = (row/ previousRow)
        print("PDR",math.log(periodicDailyReturns))
        returns[stock] =  math.log((periodicDailyReturns))
    previousRow = row
    i += 1
meanReturns = returns[stock].mean()
drift = meanReturns - (returns.var()/2)
randomness = returns.std() * np.random.normal()
#covMatrix  = returns.cov()
#print("This is the Covariance matrix \n",covMatrix)
print("MR",meanReturns,"drift",drift,"randomness ", randomness)


#Monte Carlo
T = 100 #timeframe in days
mc_sims = 100
currentPrice = df.iloc[(len(df) -1),0]
stock_sims = np.full(shape = (T,mc_sims), fill_value = 0.0)
initialPortfolio = 10000
for n in range (0,mc_sims):
    randomness = returns.std() * np.random.normal()
    dailyreturns = currentPrice * pow(math.e,(drift + randomness))
    stock_sims[:,n] = dailyreturns
    currentPrice = dailyreturns
plt.plot(stock_sims)
plt.ylabel('Portfolio Value ($)')
plt.xlabel('Days')
plt.title('MC simulation of a stock portfolio ' + stockList[0])
plt.show()