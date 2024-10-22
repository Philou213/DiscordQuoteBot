import sys
sys.path.append("scripts")
from scripts import DiscordWebhook

def sendQuote():
    DiscordWebhook.sendQuote()

if __name__ == '__main__':
    sendQuote()