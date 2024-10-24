import sys
sys.path.append("scripts")
from scripts import DiscordWebhook, GmailService

def send_discord_quote():
    DiscordWebhook.send_quote(is_french=True)

def test_gmail():
    GmailService.main()

if __name__ == '__main__':
    test_gmail()