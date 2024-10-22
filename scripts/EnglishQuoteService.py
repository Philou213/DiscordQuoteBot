from objects import QuoteObject

#Get the english daily quote
def getDailyQuote():
    quoteObject = QuoteObject.createQuote("Apples are green","Philou")
    return quoteObject
