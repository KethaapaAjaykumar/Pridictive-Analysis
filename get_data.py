# -*- coding: utf-8 -*-
"""
Get Bitcoin historical data from BitcoinCharts.
Works with Python 3.
"""

import os
import csv
from datetime import timedelta, datetime
import requests
import settings

def get(path_file='data/btc_data_hourly.csv', period='Hourly', market='bitstampUSD'):
    """
    Fetches Bitcoin historical data and writes it to a CSV file.
    """
    print(f"Initializing data retrieval for market '{market}' ({period} intervals)...")
    
    # Ensure output directory exists
    output_dir = os.path.dirname(path_file)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        
    header = ["Timestamp", "Open", "High", "Low", "Close", "Volume_BTC",
              "Volume_Currency", "Weighted_Price"]

    with open(path_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=',')
        writer.writerow(header)

        period_to_call = False

        # 1 API CALL
        if period in ['Weekly', 'Daily', '12-hour']:
            url = f"{settings.URL_DATA_BASE}m={market}&i={period}&c=1&s={settings.DATE_START.isoformat()}&e={settings.DATE_END.isoformat()}"
            try:
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()
                for d in data:
                    writer.writerow(d)
            except Exception as e:
                print(f"Error fetching data from API: {e}")
                return

        elif period in ['6-hour', '2-hour']:
            period_to_call = 365 # 1 API CALL per year
        elif period in ['Hourly', '30-min', '15-min']:
            period_to_call = 30 # 1 API CALL per month
        elif period == '5-min':
            period_to_call = 7 # 1 API CALL per week
        else:
            period_to_call = 1 # 1 API CALL per day

        if period_to_call:
            delta = settings.DATE_END - settings.DATE_START
            i = 0
            last_valid_data = None
            while i <= delta.days:
                date_start = settings.DATE_START + timedelta(days=i)
                date_end = settings.DATE_START + timedelta(days=i+period_to_call)
                url = f"{settings.URL_DATA_BASE}m={market}&i={period}&c=1&s={date_start.isoformat()}&e={date_end.isoformat()}"
                
                try:
                    response = requests.get(url)
                    response.raise_for_status()
                    data = response.json()
                    if data:
                        for d in data:
                            writer.writerow(d)
                        last_valid_data = data
                except Exception as e:
                    print(f"URL not available or failed for range {date_start.isoformat()} to {date_end.isoformat()}: {e}")
                
                i += period_to_call + 1
                print(f"{min(i, delta.days + 1)} of {delta.days + 1} days loaded...")

            if last_valid_data:
                print("Last Timestamp: " + 
                      datetime.fromtimestamp(int(last_valid_data[-1][0])).strftime('%Y-%m-%d %H:%M:%S'))
            else:
                print("No data was retrieved.")

    print(f"Data retrieval complete. Saved to: {path_file}")

if __name__ == '__main__':
    get('data/btc_data_hourly.csv', period=settings.PERIOD, market=settings.MARKET)

