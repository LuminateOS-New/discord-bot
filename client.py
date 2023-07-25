import discord

intents = discord.Intents.default()
intents.presences = True
intents.members = True
intents.messages = True

bot_token = 'MTEzMzMwMTk0MjA5ODA4Nzk5Nw.GLSU1J.1yl1Ly6jxTuz_C4_PLGr9iO2IYuhAVfoZrTV3I'

start_channel_id = 1132982850296221768

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Logged in as {client.user.name}')
    channel = client.get_channel(start_channel_id)
    if channel:
        await channel.send(f"{client.user.name} is online!")

client.run(bot_token)
