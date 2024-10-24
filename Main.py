import sys
sys.path.append("scripts")
from scripts import DiscordWebhook, FrenchQuoteService

def send_discord_quote():
    DiscordWebhook.send_quote(is_french=True)

if __name__ == '__main__':
    send_discord_quote()