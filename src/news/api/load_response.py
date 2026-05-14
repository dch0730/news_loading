import requests

def load_response(url:str,parameters:dict):
    
    response=requests.get(url, params=parameters)

    
    return response