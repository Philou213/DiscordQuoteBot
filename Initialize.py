import subprocess

#Install packages
packages = ['discord-webhook', 'requests']

for package in packages:
    subprocess.check_call(['pip', 'install', package])