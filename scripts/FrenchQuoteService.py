from objects import QuoteObject

#Get the french daily quote

def getDailyQuote():
    quoteObject = QuoteObject.createQuote("Les pommes sont vertes","Philou")
    return quoteObject
