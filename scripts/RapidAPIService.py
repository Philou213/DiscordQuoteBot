import requests
import sys
sys.path.append("objects")
import QuoteObject

RAPID_API_KEY_FILE_LOCATION = "keys/RAPID_API_KEY.txt"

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

def generateRandomQuote():
    response = requests.get(url, headers=headers, params=querystring)
    json = response.json()
    author = json['originator']['name']
    quote = json['content']
    quoteObject = QuoteObject.createQuote(quote,author)
    return quoteObject
