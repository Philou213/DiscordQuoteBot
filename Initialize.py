import subprocess

#Install packages
packages = ['DiscordWebhook']

for package in packages:
    subprocess.check_call(['pip', 'install', package])