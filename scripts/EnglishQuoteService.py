from objects import QuoteObject

#Get the english daily quote and the author
def get_daily_quote():
    quoteObject = QuoteObject.create_quote("Apples are green","Philou")
    return quoteObject
