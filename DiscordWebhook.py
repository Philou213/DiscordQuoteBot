from discord_webhook import DiscordWebhook

WEBHOOKS_URL = ["https://discord.com/api/webhooks/1146497559104331857/Awu1DRWvUotoeKgm0ZTptLHJjN0H5ewITW_EevPl9GNh-cpwkwfr94JLUulvOSnXps_E"]

def sendQuote():
    quote = "Test"
    for webhookUrl in WEBHOOKS_URL:
        webhook = DiscordWebhook(url=webhookUrl, content=quote)
        response = webhook.execute()

sendQuote()