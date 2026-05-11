# talk to the FRED API and return clean data. -- Translator
import os
import requests
from dotenv import load_dotenv

load_dotenv(dotenv_path="../.env")

FRED_API_KEY = os.getenv("FRED_API_KEY")

def fetch_id(series_id: str, observation_start: str) -> list:
    """
    fetching dataponits from the website

    Parameters
    ==========
    series_id: "DGS10";
    observation_start:  observationstart time, 
    
    Return
    ======
    return a list of data points(multiple date/value pairs)"""
    # api_key = FRED_API_KEY
    # file_type = "json"
    
    url = "https://api.stlouisfed.org/fred/series/observations"
    params = {"series_id": series_id,
              "observation_start": observation_start,
              "api_key": FRED_API_KEY,
              "file_type": "json",
              }
    response = requests.get(url, params=params).json()
    #calling json gets back a big dictionary
    observations_records = response["observations"]
    # we only need the observations, which is also a big dictionary
    # now we only need to filter all but "date" and "value"
    dates = [item["date"] for item in observations_records]
    values = [item["value"] for item in observations_records]
    dates_values = []
    for date, value in zip(dates, values):
        d = {"date": date, "value": value}
        if value != ".":
            dates_values.append(d)
    return dates_values