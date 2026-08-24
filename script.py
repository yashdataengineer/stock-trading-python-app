import requests
import os
import time
import csv
from dotenv import load_dotenv
load_dotenv()


API_KEY = os.getenv("MY_KEY")
limit = 1000
url = f"https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit={limit}&sort=ticker&apiKey={API_KEY}"
tickers = []

example_ticker = {'ticker': 'GMOC',
'name': 'GMO Ultra-Short Income ETF',
'market': 'stocks',
'locale': 'us',
'primary_exchange': 'ARCX',
'type': 'ETF',
'active': True,
'currency_name': 'usd',
'cik': '0001352662',
'composite_figi': 'BBG01Y3925J7',
'share_class_figi': 'BBG01Y3926Y8',
'last_updated_utc': '2026-08-24T06:09:34.727361905Z'}

fieldnames = list(example_ticker.keys())
output_csv = 'tickers.csv'

try:
    response = requests.get(url)
    data = response.json()

    for ticker in data['results']:
        tickers.append(ticker)

    next_url = data.get('next_url')
    while next_url:
        print('requesting next page', next_url)
        time.sleep(15)
        response = requests.get(next_url + f'&apiKey={API_KEY}')
        data = response.json()
        if data.get('status') == 'ERROR':
            print('API error, backing off:', data.get('error'))
            time.sleep(60)
            continue
        for ticker in data['results']:
            tickers.append(ticker)
        next_url = data.get('next_url')
finally:
    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for ticker in tickers:
            row = {key: ticker.get(key, '') for key in fieldnames}
            writer.writerow(row)
    print(f'Wrote {len(tickers)} rows to {output_csv}')