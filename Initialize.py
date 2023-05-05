import subprocess

#Install packages
packages = ['requests', 'openai', 'openai_secret_manager']

for package in packages:
    subprocess.check_call(['pip', 'install', package])