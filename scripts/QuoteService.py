import RapidAPIService

def getQuote():
    quoteElements = RapidAPIService.generateRandomQuote()
    quote = '"' + quoteElements[0] + '" ' + quoteElements[1]
    return quote
