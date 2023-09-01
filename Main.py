import sys
sys.path.append("scripts")
import DiscordWebhook

def sendQuote():
    DiscordWebhook.sendQuote()

def addWebhook(url):
    print(url)
    return(url)

if __name__ == '__main__':
    sendQuote()