import FrenchQuoteService

def getQuote():
    generatedQuote = FrenchQuoteService.getDailyQuote()
    quote = '"' + generatedQuote['quote'] + '" ' + generatedQuote['author']
    return quote
