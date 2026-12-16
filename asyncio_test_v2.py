import asyncio
import aiohttp
import os
import time

api_key = os.getenv('ALPHAVANTGAGE_API_KEY')
url = 'https://www.alphavantage.co/query?function=OVERVIEW&symbol={}&apikey={}'
symbols = ['AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'GOOG', 'TSLA', 'MSFT', 'AAPL', 'AAPL', 'GOOG', 'TSLA', 'MSFT']
results = []


start = time.time()
def get_tasks(session):
    tasks = []
    for symbol in symbols:
        tasks.append(session.get(url.format(symbol, api_key), ssl= False))
    return tasks

async def get_symbols():
    async with aiohttp.ClientSession() as session:
        tasks = get_tasks(session)
        responses = await asyncio.gather(*tasks)
        for response in responses:
            results.append(await response.json())

#get_symbols()

asyncio.run(get_symbols())

# loop = asyncio.get_event_loop()
# loop.run_until_complete(get_symbols())
end = time.time()
total_time = end - start
print("It took {} seconds to nake {} API calls".format(total_time, len(symbols)))
print('You did it!')

