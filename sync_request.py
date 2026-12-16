import asyncio
import httpx
import os
import time

api_key = os.getenv('ALPHAVANTGAGE_API_KEY')
url = 'https://www.alphavantage.co/query?function=OVERVIEW&symbol={}&apikey={}'
symbols = ['AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'AAPL', 'GOOG', 'TSLA', 'MSFT']
results = []
start = time.time()
for symbol in symbols:
    print('Working on symbol {}'.format(symbol))
    response = httpx.get(url.format(symbol, api_key))
    results.append(response.json())
end = time.time()
total_time = end - start
print("It took {} seconds to nake {} API calls".format(total_time, len(symbols)))
print('You did it!')

