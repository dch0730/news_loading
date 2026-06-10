import logging

import requests

def load_response(url:str,parameters:dict):
    try:
        response=requests.get(url, params=parameters, timeout=10)
        response.raise_for_status()  # HTTP 오류가 발생하면 예외를 발생시킵니다.
    except requests.RequestException as e:
        logging.error(f"Error fetching API response: {e}")
        raise

    return response