import RapidAPIService

def getQuote():
    generatedQuote = RapidAPIService.generateRandomQuote()
    quote = '"' + generatedQuote['quote'] + '" ' + generatedQuote['author']
    return quote
