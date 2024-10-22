from objects import QuoteObject

#Get the French daily quote and the author

def get_daily_quote():
    quoteObject = QuoteObject.create_quote("Les pommes sont vertes","Philou")
    return quoteObject
