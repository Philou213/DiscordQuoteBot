from discord_webhook import DiscordWebhook
import QuoteService

DISCORD_WEBHOOKS_FILE_LOCATION = "keys/DISCORD_WEBHOOKS.txt"
PING = "@everyone"
QUOTE_MESSAGE = "Citation du jour :"

def fetchWebhooks():
    webhookUrl = []
    with open(DISCORD_WEBHOOKS_FILE_LOCATION, "r") as f:
        for line in f:
            webhookUrl.append(line.strip())
    return webhookUrl

def sendQuote():
    quote = QuoteService.getQuote()
    msg = PING + " " + QUOTE_MESSAGE + " " + quote
    webhooksUrls =  fetchWebhooks()
    #for webhookUrl in webhooksUrls:
    #    webhook = DiscordWebhook(url=webhookUrl, content=msg)
    #    response = webhook.execute()