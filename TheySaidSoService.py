import requests

TOKEN_FILE_LOCATION = "THEY_SAID_SO_TOKEN.txt"
def getApiToken():
    with open(TOKEN_FILE_LOCATION, "r") as f:
        api_key = f.read().strip()
    return api_key
    
language = 'fr'
api_token = getApiToken()

url = 'https://quotes.rest/qod/languages'
headers = {'content-type': 'application/json',
	   'X-TheySaidSo-Api-Secret': format(api_token)}

response = requests.get(url, headers=headers)
if (response.status_code != 200):
    print(response)
else:
    quotes=response.json()['contents']['quotes'][0]
    print(quotes)