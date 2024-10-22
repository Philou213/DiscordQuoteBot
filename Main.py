import sys
sys.path.append("scripts")
from scripts import DiscordWebhook

def sendDiscordQuote():
    DiscordWebhook.sendQuote(isFrench=True)

if __name__ == '__main__':
    sendDiscordQuote()