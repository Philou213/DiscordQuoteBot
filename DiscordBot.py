import discord
from discord.ext import commands
import QuoteService

# Define the intents your bot will use
intents = discord.Intents.default()
intents.typing = False
intents.presences = False

# Create a bot instance with specified intents
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Logged on as {bot.user}!')
    for guild in bot.guilds: # Loop through each server
        channel = next((chan for chan in guild.channels if isinstance(chan, discord.TextChannel)), None)

        if channel:
            #quote = QuoteService.getQuote()
            #print(quote)
            await channel.send("quote")

# Run the bot with the token
bot.run('MTE0NDYxMjE1MjM0NzQ4MDE0NQ.GcYKND._Sd7MguOct5VYEMA4OZPQ3Sg-Qi8mnBL5c8t5E')
