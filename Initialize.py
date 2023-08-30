import subprocess

#Install packages
packages = ['requests', 'openai', 'discord.py', 'DiscordWebhook']

for package in packages:
    subprocess.check_call(['pip', 'install', package])