#vs code ctrl + comments out multiple lines ctrl + l 'clears the terminal (it doesn't)
# you can use the type() function to return the data type of the field e.g is it a pandas dataframe, a dictionary etc.
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
plt.style.use('dark_background') # just changes the style of plots

import yfinance as yf

msft = yf.Ticker('jpm') #grabs the sharenames info from yfinance
#print(type(msft.info)) #shows us that the msft.info is actually a dictionary 
# therefore we can access the data from its key allowing us to easily access data points by invoking its key
stockinfo = msft.info #returns a dictionary

for key,value in stockinfo.items():
    print(key, ":" ,value)

# numshares = msft.info['sharesOutstanding'] # if we wish to get the number of shares of the company all we have to do is use['keyname'] to return the data
# print(numshares)

#     msft.splits will return the when a company has changed its stock split (increasing/decreasing the number of available stocks) and by how much/little
#     major_holders returns the major holders of the stock and how much of the stock these people (often institutions own)
#     institutional_holders returns the names of the institutinos holding the stock and how much of the stock they own
#     dividens will return the amount of dividends a stock will return and when it has been changed
#     recommendations return stock evaluations e.g should the stock be bought and buy what company this was by e.g Deutsche Bank this is currently broken
 
# print(msft.institutional_holders)



# #Below is some code showing how yfinance can be used to retrieve and plot information #
# # using print(type(msft.dividends)) we can see that dividens are stored as a pandas data frame

# df = msft.dividends
# data = df.resample('Y').sum() #restructures the data frame into a new one by collating all the dataframes which occur within the same year, .sum() just adds the values of the 
# # data e.g the dividens when collating the data so data is the cumulative dividends paid back within that year.
# #'Y' just samples it by year it could be '2Y', '17 min' etc. for example. See documentation https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.resample.html

# data = data.reset_index() #resets the index by using a default 0-n with n being the final data set instead of using the previous index
    # # in dividends the 'index' would have been the dates e.g 2003-12-31 but now it is 0,1,2,3 etc.
    # # the old index of the date is now a column within the data frame. If you don't like this you can use the .drop method
    # # see documentation https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.reset_index.html

# data['Year'] = data['Date'].dt.year # adds a new column of year to the data, we had a Date column before which wasn't concise
# # e.g  2003-12-31 00:00:00-05:00, the Date column is still useful hence why its there.

# #print(data)
# plt.figure() #makes a new plot think back to r

# plt.bar(data['Year'], data['Dividends']) # sets the x and y axis using the data columns and graphs a bar chart
# plt.ylabel('Dividends Yield ($)')
# plt.xlabel('Year')
# plt.title('Microsoft Dividends History')
# plt.xlim(2002,2020) # limits the time period plotted
# plt.show()



# # Now the big boy stuff - HISTORICAL DATA#

#     #.history(period = 'max') returns us the general stock data of a stock over a specified time period in this case it gives us all the available stock data
#     #you can change the period to be '1d', '5d' , '1y', '2y', '2m' etc.
#     # or you can give a specific time period using .history(start ='YYYY-MM-DD', end = 'YYYY-MM-DD')

# df1 = msft.history(period = 'max')
# plt.figure()
# plt.plot(df1['High']) #plots all the closing prices of the stock
# plt.show()

# # you can plot the Open price, closing price, lowest/highest valuations of that day etc.



#Now if you wanted to look at historical data up to today you can do it as such 
today = datetime.now().date().strftime("%Y-%m-%d") #gets the current time -> date -> converts it into the string format yfinance uses

df1 = msft.history(start = '2007-01-01', end = '2009-12-31')
print(df1)
plt.figure()
plt.plot(df1['Close']) #plots all the closing prices of the stock
plt.xlabel('Year')
plt.ylabel('Price($)')
plt.show()



#IF You want to look at different stocks/securities etc 

# securities  = ['voo','aapl','msft','tsla','nvda']

# df = pd.DataFrame() # creates an empty dataframe
# for security in securities:
#     df[security] = yf.Ticker(security).history(start = '2007-01-01', end = today).Close
# print(df)
# plt.figure()
# plt.plot(df) #plots all the closing prices of the stock
# plt.xlabel('Year')
# plt.ylabel('Price($)')
# plt.show()
