# discord.py import
import discord

# allow the bot intents
intents = discord.Intents.default()
intents.presences = True
intents.members = True
intents.messages = True

# DO NOT EDIT OR DISTRIBUTE!!!
bot_token = 'MTEzMzMwMTk0MjA5ODA4Nzk5Nw.GLSU1J.1yl1Ly6jxTuz_C4_PLGr9iO2IYuhAVfoZrTV3I'

# will send a message to this channel upon bot startup
start_channel_id = 1132982850296221768

# Start of bot
client = discord.Client(intents=intents)

# sends a message to start_channel_id upon startup
@client.event
async def on_ready():
    print(f'Logged in as {client.user.name}')
    channel = client.get_channel(start_channel_id)
    if channel:
        await channel.send(f"{client.user.name} is online!")

# End of bot

# Starts the bot
client.run(bot_token)
