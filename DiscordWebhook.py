from discord_webhook import DiscordWebhook

DISCORD_WEBHOOKS_FILE_LOCATION = "DISCORD_WEBHOOKS.txt"

def fetchWebhooks():
    webhookUrl = []
    with open(DISCORD_WEBHOOKS_FILE_LOCATION, "r") as f:
        for line in f:
            webhookUrl.append(line.strip())
    return webhookUrl

def sendQuote():
    quote = "Test"
    webhooksUrls =  fetchWebhooks()
    for webhookUrl in webhooksUrls:
        webhook = DiscordWebhook(url=webhookUrl, content=quote)
        response = webhook.execute()