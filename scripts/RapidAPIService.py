import requests
import sys
sys.path.append("objects")
import QuoteObject

url = "https://quotes15.p.rapidapi.com/quotes/random/"

querystring = {"language_code":"fr"}

headers = {
	"X-RapidAPI-Key": "016fdb51a5msh4de599e8743a811p1e8647jsna576f660f441",
	"X-RapidAPI-Host": "quotes15.p.rapidapi.com"
}

def generateRandomQuote():
    response = requests.get(url, headers=headers, params=querystring)
    json = response.json()
    author = json['originator']['name']
    quote = json['content']
    quoteObject = QuoteObject.createQuote(quote,author)
    return quoteObject
