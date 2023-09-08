import requests
import time
import sys
sys.path.append("objects")
import QuoteObject

RAPID_API_KEY_FILE_LOCATION = "keys/RAPID_API_KEY.txt"
MAX_CHARACTERS_QUOTE = 600
SLEEP_TIME = 1

def fetchApiKey():
    apiKey = ""
    with open(RAPID_API_KEY_FILE_LOCATION, "r") as f:
        apiKey = f.read().strip()
    return apiKey

url = "https://quotes15.p.rapidapi.com/quotes/random/"
querystring = {"language_code":"fr"}
headers = {
	"X-RapidAPI-Key": fetchApiKey(),
	"X-RapidAPI-Host": "quotes15.p.rapidapi.com"
}

def isQuoteLengthAcceptable(quote):
    if len(quote) <= MAX_CHARACTERS_QUOTE:
        return True
    print('long')
    return False

def generateRandomQuote():
    quoteAcceptable = False
    while not quoteAcceptable:
        response = requests.get(url, headers=headers, params=querystring)
        json = response.json()
        quote = json['content']
        print(quote)
        author = json['originator']['name']
        if isQuoteLengthAcceptable(quote):
            quoteAcceptable = True
        else:
            time.sleep(SLEEP_TIME)

    quoteObject = QuoteObject.createQuote(quote,author)
    return quoteObject
