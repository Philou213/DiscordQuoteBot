import subprocess

#Install packages
packages = ['discord-webhook', 'requests', 'google-api-python-client', 'google-auth-oauthlib', 'google-auth', 'google-auth-httplib2', 'beautifulsoup4']

for package in packages:
    subprocess.check_call(['pip', 'install', package])