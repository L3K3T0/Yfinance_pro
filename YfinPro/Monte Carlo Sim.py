import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime as dt
#from  pandas_datareader import data as pdr
import yfinance as yf

def get_data(stock,start,end):
    stockData = yf.Ticker(stock).history(start = start, end = end).Close
    returns = stockData.pct_change()
    meanReturns = returns.mean()
    covMatrix = returns.cov()##
    return meanReturns, covMatrix
today = dt.now().date().strftime("%Y-%m-%d") #gets the current time -> date -> converts it into the string format yfinance uses

stockList = ['jpm','bcs','mbwm']
df = pd.DataFrame() # creates an empty dataframe
for stock in stockList:
    df[stock] = yf.Ticker(stock).history(start = '2007-01-01', end = today).Close
print(df)
returns = df.pct_change()
meanReturns = returns.mean()
covMatrix  = returns.cov()
print(meanReturns,covMatrix)

# Don't need this as we are not simulating a stock portfolio - just an individual stock
weights = np.random.random(len(meanReturns)) # this is the random events, need this to add up to 1
weights /= np.sum(weights) 

#Monte Carlo simulation code

mc_sims = 100
T =100 # timeframe in days

# Define the arrays to store info
#Mean returns 
meanM = np.full(shape = (T,len(weights)), fill_value = meanReturns)
print(meanM)
meanM = meanM.T
print(meanM)
initialPortfolio = 10000
portfolio_sims = np.full(shape = (T,mc_sims), fill_value = 0.0)
#cholesky decomposition is there to ensure that the financial assets move somewhat together
# by adding a little bit of correlation between the financial assets.
# there to not overfit data - basically the algorithm doesn't work for new data
for n in range(0,mc_sims):
    #MC loops
    # We will assume daily retunrs are distributed by normal distribution
    # use Cholesky Decompostion
    Z = np.random.normal(size = (T,len(weights)))
    L = np.linalg.cholesky(covMatrix)
    dailyReturns = meanM + np.inner(L,Z)
    portfolio_sims[:,n] = np.cumprod(np.inner(weights,dailyReturns.T)+1) * initialPortfolio
plt.plot(portfolio_sims)
plt.ylabel('Portfolio Value ($)')
plt.xlabel('Days')
plt.title('Monte Carlo simulation of a stock portfolio')
plt.show()

def mcVaR(returns, alpha = 5):
    # Outputs a percentile n return distribution at a given confidence level alpha
    # if var(95) = 3% it means there is a 5% chance to lose
    #3% or more on a given day
    if isinstance(returns, pd.Series):
        return np.percentile(returns,alpha)
    else:
        raise TypeError("Expected a pandas data series")
    
def mcCVaR(returns, alpha = 5): # average(mean) loss in the worst-case scenarios
    # In cvar(95)  = 4.5% means in the worst 5% of returns you are expected to lose 4.5%
    # of your portfoliok
    # Outputs the expected shortfall to a given confidence level alpha
    if isinstance(returns, pd.Series):
        # subsection of returns series which is below the VaR confidence level
        belowVaR = returns <= mcVaR(returns,alpha=alpha)
        return returns[belowVaR].mean()
    else:
        raise TypeError("Expected a pandas data series")
# takes returns the last element of the time set
# the final value of each of the MC generated stock price
portResults = pd.Series(portfolio_sims[-1,:])

VaR = initialPortfolio - mcVaR(portResults,alpha = 5)
CVaR = initialPortfolio - mcCVaR(portResults, alpha = 5)

print('VaR ${}'.format(round(VaR,2)))
print('CVaR ${}'.format(round(CVaR,2)))