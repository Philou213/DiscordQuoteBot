from objects import QuoteObject
import GmailService
import re

#Get the French daily quote and the author

# Find the last punctuation mark (.,!?) and capture the content after it
def get_content(text):
    match = re.search(r'([.,!?])([^.,!?]*)$', text.strip())
    if match:
        quote = text[:match.start(2)].strip()
        author = match.group(2).strip()
        return quote, author
    return None, None

def get_daily_quote():
    quoteMsg = GmailService.get_quote()
    quote = None
    author = None
    if quoteMsg:
        quote,author = get_content(quoteMsg)
    if quote is None:
        quote = "La difficulté attire l'esprit de l'invention."
    if author is None:
        author = "Auteur inconnu"
    quoteObject = QuoteObject.create_quote(quote,author)
    return quoteObject
