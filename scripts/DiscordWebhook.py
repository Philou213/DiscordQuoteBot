from discord_webhook import DiscordWebhook
import QuoteService

#Send a daily quote in English/French on all webhooks

DISCORD_WEBHOOKS_FILE_LOCATION = "keys/DISCORD_WEBHOOKS.txt"
PING = "@everyone"
QUOTE_MESSAGE = "Citation du jour :"

def fetch_webhooks():
    webhookUrl = []
    with open(DISCORD_WEBHOOKS_FILE_LOCATION, "r") as f:
        for line in f:
            webhookUrl.append(line.strip())
    return webhookUrl

def send_quote(is_french: bool):
    quote = QuoteService.get_quote(is_french=is_french)
    msg = PING + " " + QUOTE_MESSAGE + " " + quote
    webhooksUrls =  fetch_webhooks()
    for webhookUrl in webhooksUrls:
        webhook = DiscordWebhook(url=webhookUrl, content=msg)
        webhook.execute()