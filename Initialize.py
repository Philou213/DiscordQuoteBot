import subprocess

#Install packages
packages = ['requests', 'openai', 'discord.py']

for package in packages:
    subprocess.check_call(['pip', 'install', package])