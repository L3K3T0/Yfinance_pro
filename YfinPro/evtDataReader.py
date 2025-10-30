import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import yfinance as yf
import numpy as np
import sys
#.history() returns a dataFrame
#.history().close returns a series

# I need to calculate the percentage change over a 100 day period
def get_extremeReturns(returns):
    if(isinstance(returns,pd.Series)):
        return returns.nsmallest(numExtremeLosses)

def get_stock_returns(name,start,end): # returns daily info
    
    stockData =yf.Ticker(name).history(start= start, end= end).Close
    print(type(yf.Ticker(name).history(period = 'max').Close))
    # it will search whatever axis for the specified name or index
    # we need to format it out of a date time array in order ot find the percentile
    returns = stockData.pct_change()
    # we do this to ger rid of the date column so we can get the percentile
    returns = returns.to_numpy()
    returns = pd.Series(returns)
    return returns

def get_stock_returns100d(name,start,end): # returns losses over a 100 day period
    #yf is an alias for the yfinance namespace 
    #.Ticker.(name).history(start,end).Close returns the closing prices available for the period
    stockData =yf.Ticker(name).history(start= start, end= end).Close 
    print(type(yf.Ticker(name).history(period = 'max').Close))
    stockData = stockData.to_numpy()
    stockData = pd.Series(stockData)

    # Calculate percentage change for the next 100 days
    returns = pd.Series()
    for i in range(0,(len(stockData) -100)):
        if i <= len(stockData - 1):
            returns[i] = (stockData[i + 100]- stockData[i])/stockData[i]
    return returns.nsmallest(len(returns))

stockList = ['jpm', 'mbwm', 'bcs']
returns =get_stock_returns('jpm','1990-01-01','2007-01-01')
print(returns)
initialPort =10000
numExtremeLosses = 188
confidence = 99.9 # has to be high as we are looking at extreme most values
extremeReturns = get_extremeReturns(returns)
returns100d =get_stock_returns100d('bcs','2008-09-21','2018-09-21')
# returns the historical loss data from 1998-08-09
lossNUm = 0
# for value in returns100d:
#     print(value)
#print(extremeReturns)

losses = np.full(shape = (len(returns100d),1), fill_value = 0.0)
i = 0

for loss in returns100d:
    losses[i] = initialPort * loss
    print(losses[i])
    i += 1
