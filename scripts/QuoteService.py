import FrenchQuoteService
import EnglishQuoteService

#Build the quote as text

def get_quote(is_french):
    if is_french:
        generatedQuote = FrenchQuoteService.get_daily_quote()
    else:
        generatedQuote = EnglishQuoteService.get_daily_quote()
    quote = '"' + generatedQuote['quote'] + '" ' + generatedQuote['author']
    return quote
