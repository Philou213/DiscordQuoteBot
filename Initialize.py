import subprocess

#Install packages
packages = ['DiscordWebhook', 'requests']

for package in packages:
    subprocess.check_call(['pip', 'install', package])