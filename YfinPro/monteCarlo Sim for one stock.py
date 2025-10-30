import pandas as pd # Import library containing dataframe data types
# which makes reading big data simple to do
import numpy as np # contains some additional maths and array libraries
import matplotlib.pyplot as plt # library used for plotting grpahs
from datetime import datetime as dt # used to 
#from pandas_datareader import data as pdr
import yfinance as yf

stockList = ['jpm']#,'bcs','mbwm']
df = pd.DataFrame() # creates an empty dataframe
for stock in stockList:
    df[stock] = yf.Ticker(stock).history(start = '2008-09-21', end = '2018-09-21').Close
    # returns the historical closing prices between these time periods.
print(df)
returns = df.pct_change()
meanReturns = returns.mean() 
covMatrix  = returns.cov() # returns covariance between variables
# more important when it modelling a portfolio with multiple stocks
# as it is there to simulate how different stocks in related markets tend
# to move together when it comes to prices.
print("This is the Covariance matrix \n",covMatrix)
print(meanReturns)

# # Don't need this as we are not simulating a stock portfolio - just an individual stock
# weights = np.random.random(len(meanReturns)) # this is the random events, need this to add up to 1
# weights /= np.sum(weights) 

#Monte Carlo simulation code

mc_sims = 100
T =100 # timeframe in days

# Define the arrays to store info
#Mean returns 
meanM = np.full(shape = (T,1), fill_value = meanReturns[0])
meanM = meanM.T #transpose

initialPortfolio = 10000
portfolio_sims = np.full(shape = (T,mc_sims), fill_value = 0.0)
for n in range(0,mc_sims):
    #MC loops
    # We will assume daily retunrs are distributed by normal distribution
    # use Cholesky Decompostion more relevant if we were modelling an entire portfolio within
    # which emcompassed multiple stocks, however we are only modelling the movement of one stock
    Z = np.random.normal(size = (T,1))
    #print("Z\n",Z)
    L = np.linalg.cholesky(covMatrix)
    dailyReturns = meanM + np.inner(L,Z) 
    portfolio_sims[:,n] = np.cumprod(np.inner(1,dailyReturns.T)+1) * initialPortfolio

#Plots chart of each
plt.plot(portfolio_sims)
plt.ylabel('Portfolio Value ($)')
plt.xlabel('Days')
plt.title('MC simulation of a stock portfolio, Ticker: ' + stockList[0])
plt.show()

def mcVaR(returns, alpha = 5):
    # Outputs a percentile n return distribution at a given confidence level alpha
    # if var(95) = 3% it means there is a 5% chance to lose
    #3% or more on a given day
    if isinstance(returns, pd.Series):
        return np.percentile(returns,alpha)
    else:
        raise TypeError("Expected a pandas data series")
    
    
# takes returns the last element of the time set
# the final value of each of the MC generated stock price
portResults = pd.Series(portfolio_sims[-1,:])
print(portResults)
VaR = initialPortfolio - mcVaR(portResults,alpha = 5)

print('VaR ${}'.format(round(VaR,2)))
