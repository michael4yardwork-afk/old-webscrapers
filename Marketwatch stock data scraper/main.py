import requests
import time
import random
import string
import re

def scrape_marketwatch():
    """
    Scrapes MarketWatch for PE ratios of randomly generated stock symbols and saves the data to stockdata.txt.
    """
    try:
        with open("stockdata.txt", "a") as f:  # Open in append mode
            while True:
                # Generate a random 3-letter stock symbol
                stock_symbol = ''.join(random.choices(string.ascii_uppercase, k=3))
                url = f"https://www.marketwatch.com/investing/stock/{stock_symbol}"

                try:
                    response = requests.get(url)
                    response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)

                    # Extract PE ratio using regex
                    match = re.search(r'P/E Ratio.*?<td>(.*?)</td>', response.text, re.DOTALL)
                    if match:
                        pe_ratio = match.group(1).strip()
                        print(f"Stock: {stock_symbol}, P/E Ratio: {pe_ratio}")
                        f.write(f"Stock: {stock_symbol}, P/E Ratio: {pe_ratio}\n")
                    else:
                        print(f"Stock: {stock_symbol}, P/E Ratio: Not found")
                        f.write(f"Stock: {stock_symbol}, P/E Ratio: Not found\n")

                except requests.exceptions.RequestException as e:
                    print(f"Error fetching data for {stock_symbol}: {e}")
                    f.write(f"Error fetching data for {stock_symbol}: {e}\n")
                except Exception as e:
                    print(f"An unexpected error occurred for {stock_symbol}: {e}")
                    f.write(f"An unexpected error occurred for {stock_symbol}: {e}\n")


                time.sleep(1)  # Delay to avoid overloading the server

    except Exception as e:
        print(f"A general error occurred: {e}")


if __name__ == "__main__":
    scrape_marketwatch()