"""
PredictGas is an application that provides state-by-state prediction/estimation
of Natural Gas Consumption.

The code provided here calls the PredictGas API in a parallel fashion. The function that
does this parallelization is called "concurrent_request_execution".

This allows for our clients to easily parallelize their usage of our API.

"""

import requests
import json
import pandas as pd
import time
from requests_futures.sessions import FuturesSession
import logging
from concurrent.futures import ProcessPoolExecutor


def get_gas_consumption_data(state,
                             start_date,
                             end_date,
                             current_date):

    url = "https://predictgas-671385643237.us-east4.run.app"
    content_type = "application/json"
    auth = ""
    payload = {
        "start_date": start_date,
        "end_date": end_date,
        "current_date": current_date,
        "state": state
    }
    headers = {"Content-Type": "application/json"}
    response = requests.get(url, headers=headers, params=payload)
    df = pd.DataFrame.from_dict(response.json())
    return df

def get_consumption(state,
                     start_date,
                     end_date,
                     current_date):
    """
    Residential Consumption Data will be provided between
        1. start date: first day in time series
        2. end date: last day in time series
    based around current date.

    Current date is the T Zero Date. The T Zero Date is the date
    upon which information is available.
    Dates before T0 can use historical data and dates after T0 must use forecast data

    """

    df = get_gas_consumption_data(state,
                             start_date,
                             end_date,
                             current_date)

    return df




def get_gas_consumption_data(state, start_date, end_date, current_date):
    url = "https://predictgas-671385643237.us-east4.run.app"
    content_type = "application/json"
    auth = ""
    payload = {
        "start_date": start_date,
        "end_date": end_date,
        "current_date": current_date,
        "state": state
    }
    headers = {"Content-Type": "application/json"}
    response = requests.get(url, headers=headers, params=payload)
    df = pd.DataFrame.from_dict(response.json())
    return df

if __name__ == "__main__":
    df = get_gas_consumption_data()
    print(df)


