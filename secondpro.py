import requests
import pandas as pd
import matplotlib.pyplot as plt

def fetch_covid_data(country: str = "india"):
    """Fetch COVID-19 confirmed cases for a given country from disease.sh API."""
    url = f'https://disease.sh/v3/covid-19/historical/{country}?lastdays=all'
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print("API request failed:", e)
        return {}

def process_data(data):
    """Process the JSON data into a DataFrame with dates and confirmed cases."""
    if 'timeline' not in data:
        print("No timeline data found.")
        return pd.DataFrame()

    cases = data['timeline']['cases']
    df = pd.DataFrame(list(cases.items()), columns=['Date', 'Confirmed'])
    df['Date'] = pd.to_datetime(df['Date'])
    return df

def visualize_data(df, country: str):
    """Visualize the data as a line plot."""
    if df.empty:
        print("No data to visualize.")
        return

    plt.figure(figsize=(10, 6))
    plt.plot(df['Date'], df['Confirmed'], color='green', linewidth=2)
    plt.title(f'COVID-19 Confirmed Cases in {country.title()} Over Time')
    plt.xlabel('Date')
    plt.ylabel('Confirmed Cases')
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def main():
    country = "india"  # Change to any country like "usa", "brazil", etc.
    print(f"Fetching COVID-19 data for {country.title()}...")
    raw_data = fetch_covid_data(country)
    df = process_data(raw_data)
    visualize_data(df, country)

if __name__ == "__main__":
    main()

