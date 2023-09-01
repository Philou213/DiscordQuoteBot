# QuoteBot

This repository is for my discord bot that writes quote

## Installation

1. Run Initialize.py.
2. Insert into keys/DISCORD_WEBHOOKS.txt urls to the webhooks you want to call. Each line is a new webhook. [Discord webhook support](https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks)
3. Insert into keys/RAPID_API_KEY the key that the api will use. [RapidApi support](https://rapidapi.com/martin.svoboda/api/quotes15)
    -   Create an account.
    -   Subscribe to the free plan.
    -   Check for X-RapidAPI-Key in Header parameters, this is your api key.

## How it works

1. Run Main.py to send a quote to each webhooks.
