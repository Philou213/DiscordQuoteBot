import FrenchQuoteService
import EnglishQuoteService

#Build the quote as text

def getQuote(isFrench):
    if isFrench:
        generatedQuote = FrenchQuoteService.getDailyQuote()
    else:
        generatedQuote = EnglishQuoteService.getDailyQuote()
    quote = '"' + generatedQuote['quote'] + '" ' + generatedQuote['author']
    return quote
