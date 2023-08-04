import discord
from discord.ext import commands
from discord.ext.commands import has_permissions
import asyncio
import random
import datetime
import os
from typing import Union
import argparse
import datetime
from pytz import timezone
from datetime import timedelta
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.integrations = True
client = commands.Bot(command_prefix='lumi!', intents=intents, help_command=None)
total_servers = 0

ADMIN = 1100469760107499552
MODERATOR = 1134509396169330789
DESIGNER = 1134509498707476490
DEVELOPER = 1134509464641360054
MODERATOR_COOLDOWN = commands.CooldownMapping.from_cooldown(5, 3600, commands.BucketType.user)
MODERATOR_COMMANDS = ["kick", "ban"]
NAAIN = 581429980039479296
ADMIN1 = 581429980039479296 # Naainz
ADMIN2 = 721691380308639796 # Cooler
ADMIN3 = 883684101473853441 # Emptify
ADMIN4 = 0
ADMIN5 = 0
MOD1 = 982591976392232960 # kwdk
MOD2 = 0
MOD3 = 0
MOD4 = 0
MOD5 = 0
log_channel_id = 1134391809968181351
LOG_CHANNEL = 1134391809968181351
main_channel_id = 1133702187789332510
guild_id = 1126623381354184756
GUILD_ID = 1126623381354184756
ticket_category = 1134396871004127272
ticket_answers = 1134476435462041640
CATEGORY_ID1 = 1134396871004127272
CATEGORY_ID2 = 1134395346227822644
TICKET_CHANNEL = 1134391809968181351
TEAM_ROLE1 = 1100469760107499552 # Admin
TEAM_ROLE2 = 1134509396169330789 # Moderator

STARTUP_STATUS = discord.Status.online
STARTUP_ACTIVITY = discord.Activity(type=discord.ActivityType.playing, name="Luminate")

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    msg_content = message.content.lower()
    if "how" in msg_content and "download" in msg_content and "luminate" in msg_content:
        embed = discord.Embed(
            title = "Info ℹ️",
            description = "You can't install LuminateOS right now because it's not released yet. When LuminateOS is released, it will be flashed to your smartphone like any other Android rom, a tutorial will be available upon release.",
            color = discord.Color.pink()
        )
        await message.channel.send(embed=embed)
    await client.process_commands(message)


@client.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions) and ctx.command:
        command_name = ctx.command.name
        user_id = ctx.author.id
        user_name = ctx.author.name
        message_content = ctx.message.content

        log_message = f"Unauthorized command execution:\nUser: {user_name} (ID: {user_id})\nCommand: {command_name}\nContent: {message_content}"

        log_channel = client.get_channel(log_channel_id)
        if log_channel:
            await log_channel.send(log_message)

def create_log_embed(title, description, user):
    embed = discord.Embed(title=title, description=description, color=int("edabff", 16))  # Convert hex to int
    embed.set_footer(text=f"Action by: {user}")
    return embed

# Logs
@client.event
async def on_guild_channel_create(channel):
    if channel.guild.id == guild_id:
        log_channel = client.get_guild(guild_id).get_channel(log_channel_id)
        audit_entry = await channel.guild.audit_logs(action=discord.AuditLogAction.channel_create).find(lambda e: e.target.id == channel.id)
        user = audit_entry.user if audit_entry else "Unknown"
        embed = create_log_embed("Channel Created", f"Name: {channel.name}\nType: {channel.type}", user)
        await log_channel.send(embed=embed)

@client.event
async def on_guild_channel_delete(channel):
    if channel.guild.id == guild_id:
        log_channel = client.get_guild(guild_id).get_channel(log_channel_id)
        audit_entry = await channel.guild.audit_logs(action=discord.AuditLogAction.channel_delete).find(lambda e: e.target.id == channel.id)
        user = audit_entry.user if audit_entry else "Unknown"
        embed = create_log_embed("Channel Deleted", f"Name: {channel.name}\nType: {channel.type}", user)
        await log_channel.send(embed=embed)

@client.event
async def on_guild_channel_update(before, after):
    if before.guild.id == guild_id:
        log_channel = client.get_guild(guild_id).get_channel(log_channel_id)
        audit_entry = await before.guild.audit_logs(action=discord.AuditLogAction.channel_update).find(lambda e: e.target.id == before.id)
        user = audit_entry.user if audit_entry else "Unknown"
        embed = create_log_embed("Channel Edited", f"Before: {before.name}\nAfter: {after.name}", user)
        await log_channel.send(embed=embed)

@client.event
async def on_guild_role_create(role):
    if role.guild.id == guild_id:
        log_channel = client.get_guild(guild_id).get_channel(log_channel_id)
        audit_entry = await role.guild.audit_logs(action=discord.AuditLogAction.role_create).find(lambda e: e.target.id == role.id)
        user = audit_entry.user if audit_entry else "Unknown"
        embed = create_log_embed("Role Created", f"Name: {role.name}", user)
        await log_channel.send(embed=embed)

@client.event
async def on_guild_role_delete(role):
    if role.guild.id == guild_id:
        log_channel = client.get_guild(guild_id).get_channel(log_channel_id)
        audit_entry = await role.guild.audit_logs(action=discord.AuditLogAction.role_delete).find(lambda e: e.target.id == role.id)
        user = audit_entry.user if audit_entry else "Unknown"
        embed = create_log_embed("Role Deleted", f"Name: {role.name}", user)
        await log_channel.send(embed=embed)

@client.event
async def on_guild_role_update(before, after):
    if before.guild.id == guild_id:
        log_channel = client.get_guild(guild_id).get_channel(log_channel_id)
        audit_entry = await before.guild.audit_logs(action=discord.AuditLogAction.role_update).find(lambda e: e.target.id == before.id)
        user = audit_entry.user if audit_entry else "Unknown"
        embed = create_log_embed("Role Edited", f"Before: {before.name}\nAfter: {after.name}", user)
        await log_channel.send(embed=embed)

@client.event
async def on_member_ban(guild, user):
    if guild.id == guild_id:
        log_channel = client.get_guild(guild_id).get_channel(log_channel_id)
        audit_entry = await guild.audit_logs(action=discord.AuditLogAction.ban).find(lambda e: e.target.id == user.id)
        responsible_user = audit_entry.user if audit_entry else "Unknown"
        embed = create_log_embed("Member Banned", f"User: {user}", responsible_user)
        await log_channel.send(embed=embed)

@client.event
async def on_member_warn(member, reason):
    if member.guild.id == guild_id:
        log_channel = client.get_guild(guild_id).get_channel(log_channel_id)
        embed = create_log_embed("Member Warned", f"User: {member}\nReason: {reason}", "Automod")
        await log_channel.send(embed=embed)  # In this example, we'll use "Automod" as the responsible user for warnings.

@client.event
async def on_member_remove(member):
    if member.guild.id == guild_id:
        log_channel = client.get_guild(guild_id).get_channel(log_channel_id)
        embed = create_log_embed("Member Kicked", f"User: {member}", "Automod")
        await log_channel.send(embed=embed)  # In this example, we'll use "Automod" as the responsible user for kicks.

# End of Logs

# bot startup
@client.event
async def on_ready():
    global total_servers
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="Luminate's Server"))
    print(f"Logged in as {client.user.name}")
    await client.change_presence(status=STARTUP_STATUS, activity=STARTUP_ACTIVITY)
    print(f"User ID: {client.user.id}")
    print('----------------------------------------')
    total_servers = len(client.guilds)
    print(f'Total Servers (Guilds): {total_servers}')
    print('Servers (Guilds) the bot is in:')
    for guild in client.guilds:
        print(f'- {guild.name} (ID: {guild.id})')
    print('----------------------------------------')
    channel_id = '1134391809968181351' 
    channel = client.get_channel(int(channel_id))
    
    # Define the embed and view
    embed = discord.Embed(title="Luminate Ticket Support", color=0xEDABFF)
    embed.description = "Welcome to our support center. We are here to assist you with any issues or inquiries you may have.\n\nPlease make sure to read #faq before creating a ticket.\n\nPlease select the type of ticket you need:"
    embed.set_footer(text="Choose the appropriate option below.")

    view = MyView(None)  # Pass None as the user for MyView in the on_ready event
    await channel.send(embed=embed, view=view)

def is_admin(user):
    return user.id in [ADMIN1, ADMIN2, ADMIN3, ADMIN4, ADMIN5] or user.guild_permissions.administrator

def is_mod(user):
    return user.id in [MOD1, MOD2, MOD3, MOD4, MOD5] or is_admin(user)

# Ban
@client.command()
@commands.cooldown(5, 3600, commands.BucketType.user)
async def ban(ctx, member: discord.Member, *, reason="No reason provided."):
    if member.id == NAAIN or is_admin(member):
        await ctx.send("You cannot ban this user.")
        return

    if not is_admin(ctx.author):
        await ctx.send("You are not authorized to use this command.")
        return

    try:
        await member.ban(reason=reason)
        embed = discord.Embed(title="User Banned", description=f"{member.mention} has been banned for: {reason}", color=discord.Color.red())
        embed.set_image(url="attachment://img/banned.png")
        await ctx.send(file=discord.File('img/banned.png'), embed=embed)
    except discord.Forbidden:
        await ctx.send("I don't have sufficient permissions to ban that user.")

# Kick
@client.command()
@commands.cooldown(5, 3600, commands.BucketType.user)
async def kick(ctx, member: discord.Member, *, reason="No reason provided."):
    if member.id == NAAIN or is_admin(member):
        await ctx.send("You cannot kick this user.")
        return

    if not is_mod(ctx.author):
        await ctx.send("You are not authorized to use this command.")
        return

    try:
        await member.kick(reason=reason)
        embed = discord.Embed(title="User Kicked", description=f"{member.mention} has been kicked. Reason: {reason}", color=discord.Color.gold())
        embed.set_image(url="attachment://img/kicked.png")
        await ctx.send(embed=embed, file=discord.File('img/kicked.png'))
    except discord.Forbidden:
        await ctx.send("I don't have sufficient permissions to kick that user.")

# Warn
@client.command()
@commands.cooldown(5, 3600, commands.BucketType.user)
async def warn(ctx, member: discord.Member, *, reason="No reason provided."):
    if member.id == NAAIN or is_admin(member):
        await ctx.send("You cannot warn this user.")
        return

    if not is_mod(ctx.author):
        await ctx.send("You are not authorized to use this command.")
        return

    embed = discord.Embed(title="Warning", description=f"You were warned in Luminate: {reason}", color=discord.Color.orange())
    embed.set_image(url="attachment://img/warned.png")
    try:
        await member.send(embed=embed, file=discord.File('img/warned.png'))
        await ctx.send(f"{member.mention} has been warned. Reason: {reason}")
    except discord.Forbidden:
        await ctx.send("Could not send a DM to the user. They may have disabled DMs from server members.")

# Cool down error
@ban.error
@kick.error
@warn.error
async def command_cooldown_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        remaining_time = round(error.retry_after)
        await ctx.send(f"This command is on cooldown. Please try again in {remaining_time} seconds.")
    else:
        raise error

@client.command()
async def changestatus(ctx, status_type: str, *, status_text: str = None):
    if ctx.author.id != ADMIN1:
        return await ctx.send("You are not authorized to use this command.")

    status_type = status_type.lower()
    if status_type not in ['online', 'idle', 'invisible', 'dnd']:
        await ctx.send("Invalid status type! Available options: 'online', 'idle', 'invisible', 'dnd'")
        return

    if status_type == 'online':
        await client.change_presence(status=discord.Status.online)
    elif status_type == 'idle':
        await client.change_presence(status=discord.Status.idle)
    elif status_type == 'invisible':
        await client.change_presence(status=discord.Status.invisible)
    elif status_type == 'dnd':
        await client.change_presence(status=discord.Status.do_not_disturb)

    if status_text:
        await update_activity(status_type, status_text)

    await ctx.send(f"Status updated! Bot is now {status_type.upper()}")

async def update_activity(status_type, status_text):
    activity = None
    if status_type == 'online':
        activity = discord.Game(name=status_text)
    elif status_type == 'idle':
        activity = discord.Activity(type=discord.ActivityType.idle, name=status_text)
    elif status_type == 'dnd':
        activity = discord.Activity(type=discord.ActivityType.dnd, name=status_text)

    await client.change_presence(activity=activity)


@client.command()
async def giveaway(ctx):
    authorized_admins = [ADMIN1, ADMIN2, ADMIN3, ADMIN4, ADMIN5]
    if ctx.author.id not in authorized_admins:
        return await ctx.send("You are not authorized to use this command.")

    giveaway_questions = ['Which channel will I host the giveaway in?', 'What is the prize?', 'How long should the giveaway run for (in seconds)?']
    giveaway_answers = []

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    for question in giveaway_questions:
        await ctx.send(question)
        try:
            message = await client.wait_for('message', timeout=30.0, check=check)
        except asyncio.TimeoutError:
            await ctx.send('You didn\'t answer in time. Please try again and be sure to send your answer within 30 seconds of the question.')
            return
        else:
            giveaway_answers.append(message.content)

    try:
        c_id = int(giveaway_answers[0][2:-1])
    except:
        await ctx.send(f'You failed to mention the channel correctly. Please do it like this: {ctx.channel.mention}')
        return

    channel = client.get_channel(c_id)
    prize = str(giveaway_answers[1])
    time = int(giveaway_answers[2])

    await ctx.send(f'The giveaway for {prize} will begin shortly.\nPlease direct your attention to {channel.mention}, this giveaway will end in {time} seconds.')

    give = discord.Embed(color=0x2ecc71)
    give.set_author(name=f'GIVEAWAY TIME!', icon_url='https://i.imgur.com/VaX0pfM.png')
    give.add_field(name=f'{ctx.author.name} is giving away: {prize}!', value=f'React with 🎉 to enter!\n Ends in {round(time/60, 2)} minutes!', inline=False)
    end = datetime.datetime.utcnow() + datetime.timedelta(seconds=time)
    give.set_footer(text=f'Giveaway ends at {end.strftime("%m/%d/%Y, %H:%M")} UTC!')
    my_message = await channel.send(embed=give)

    await my_message.add_reaction("🎉")
    await asyncio.sleep(time)

    new_message = await channel.fetch_message(my_message.id)

    users = []
    async for user in new_message.reactions[0].users():
        if user != client.user:
            users.append(user)

    winner = random.choice(users)

    winning_announcement = discord.Embed(color=0xff2424)
    await ctx.send(f"||{winner.mention}||")
    winning_announcement.set_author(name=f'THE GIVEAWAY HAS ENDED!', icon_url='https://i.imgur.com/DDric14.png')
    winning_announcement.add_field(name=f'🎉 Prize: {prize}', value=f'🥳 **Winner**: {winner.mention}\n 🎫 **Number of Entrants**: {len(users)}', inline=False)
    winning_announcement.set_footer(text='Thanks for entering!')
    await channel.send(embed=winning_announcement)

@client.event
async def on_message(message):
    authorized_admins = [ADMIN1, ADMIN2, ADMIN3, ADMIN4, ADMIN5]
    if message.author.id in authorized_admins and isinstance(message.channel, discord.DMChannel):
        if message.content.startswith('!message'):
            args = message.content.split(' ')
            if len(args) >= 4:
                server_id = int(args[1])
                channel_id = int(args[2])
                target_message = ' '.join(args[3:])
                await send_message_to_server_channel(server_id, channel_id, target_message)
            else:
                await message.channel.send('Invalid command format. Please use: !message <server_id> <channel_id> <message>')
    await client.process_commands(message)

async def send_message_to_server_channel(server_id, channel_id, message_content):
    try:
        server = client.get_guild(server_id)
        if not server:
            raise ValueError("Invalid server ID!")

        channel = server.get_channel(channel_id)
        if not channel:
            raise ValueError("Invalid channel ID!")

        await channel.send(message_content)
        print(f"Message sent in server '{server.name}' channel '{channel.name}': {message_content}")
    except Exception as e:
        print(f"Error: {e}")

@client.command()
async def reroll(ctx, channel: discord.TextChannel, id_: int):
    authorized_admins = [ADMIN1, ADMIN2, ADMIN3, ADMIN4, ADMIN5]
    if ctx.author.id not in authorized_admins:
        return await ctx.send("You are not authorized to use this command.")

    try:
        new_message = await channel.fetch_message(id_)
    except:
        await ctx.send("Incorrect id.")
        return

    users = []
    async for user in new_message.reactions[0].users():
        if user != client.user:
            users.append(user)

    winner = random.choice(users)

    reroll_announcement = discord.Embed(color=0xff2424)
    await ctx.send(f"||{winner.mention}||")
    reroll_announcement.set_author(name=f'The giveaway was re-rolled by the host!', icon_url='https://i.imgur.com/DDric14.png')
    reroll_announcement.add_field(name=f'🥳 New Winner:', value=f'{winner.mention}', inline=False)
    await channel.send(embed=reroll_announcement)
# End of Giveaway

# Lock a channel
@client.command()
async def lock(ctx, channel: discord.TextChannel = None):
    if ctx.author.id  == ADMIN1 or ADMIN2 or ADMIN3 or ADMIN4 or ADMIN5:
        await ctx.send("You don't have permission to use this command.")
        return

    ctx.message.delete()
    channel = channel or ctx.channel
    overwrite = channel.overwrites_for(ctx.guild.default_role)
    overwrite.send_messages = False
    await channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    await channel.send(file=discord.File('img/locked.png'))
    await ctx.send(f'The channel {channel.mention} has been locked. Please wait for an admin to unlock the channel. Thank you! <a:wave:813332018808799252>')

# Unlock a channel
@client.command()
async def unlock(ctx, channel: discord.TextChannel = None):
    if ctx.author.id == ADMIN1 or ADMIN2 or ADMIN3 or ADMIN4 or ADMIN5:
        await ctx.send("You don't have permission to use this command.")
        return

    ctx.message.delete()
    channel = channel or ctx.channel
    overwrite = channel.overwrites_for(ctx.guild.default_role)
    overwrite.send_messages = True
    await channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    await channel.send(file=discord.File('img/unlocked.png'))
    await ctx.send(f'The channel {channel.mention} has been unlocked. Thank you for your patience! <a:wave:813332018808799252>')

# Purge messages
@client.command()
async def purge(ctx, num_messages: int):
    if not ctx.author.guild_permissions.administrator and not ctx.author.guild_permissions.manage_messages:
        return await ctx.send("You don't have permission to use this command.")

    if num_messages <= 0:
        return await ctx.send("Please provide a positive number of messages to purge.")

    try:
        deleted_messages = await ctx.channel.purge(limit=num_messages + 1)  # +1 to include the command itself
        await ctx.send(f"Successfully purged {len(deleted_messages) - 1} messages.")
    except discord.Forbidden:
        await ctx.send("I don't have permission to delete messages.")
    except discord.HTTPException:
        await ctx.send("Failed to purge messages. An error occurred.")


@client.command()
async def announce(ctx):
    authorized_admins = [ADMIN1, ADMIN2, ADMIN3, ADMIN4, ADMIN5]
    if ctx.author.id not in authorized_admins:
        return await ctx.send("You are not authorized to use this command.")

    def check_author(m):
        return m.author == ctx.author

    await ctx.send("Please enter the name of the person making the announcement within the next 2 minutes.")
    try:
        name_msg = await client.wait_for("message", check=check_author, timeout=120)
        name = name_msg.content
    except asyncio.TimeoutError:
        return await ctx.send("Name not provided in time. Announcement creation cancelled.")

    await ctx.send("Please enter the embed title within the next 2 minutes.")
    try:
        title_msg = await client.wait_for("message", check=check_author, timeout=120)
        title = title_msg.content
    except asyncio.TimeoutError:
        return await ctx.send("Embed title not provided in time. Announcement creation cancelled.")

    await ctx.send("Please enter the embed body within the next 2 minutes.")
    try:
        body_msg = await client.wait_for("message", check=check_author, timeout=120)
        body = body_msg.content
    except asyncio.TimeoutError:
        return await ctx.send("Embed body not provided in time. Announcement creation cancelled.")

    hex_code = "edabff" 
    color = int(hex_code, 16)

    embed = discord.Embed(title=title, description=body, timestamp=ctx.message.created_at, color=color)
    embed.set_footer(text="Announcement by " + name)
    
    channel = client.get_guild(guild_id).get_channel(main_channel_id)
    await channel.send(embed=embed)

@client.command()
async def userinfo(ctx, member: discord.Member = None):
    member = member or ctx.author

    # Gather user information
    creation_date = member.created_at.strftime('%Y-%m-%d %H:%M:%S')
    join_date = member.joined_at.strftime('%Y-%m-%d %H:%M:%S')
    message_count = await get_message_count(ctx, member)

    # Create an embed with user information
    embed = discord.Embed(title=f'User Info - {member}', color=0x7289da)
    embed.add_field(name='Creation Date', value=creation_date, inline=False)
    embed.add_field(name='Join Date', value=join_date, inline=False)
    embed.add_field(name='Message Count', value=message_count, inline=False)

    await ctx.send(embed=embed)

async def get_message_count(ctx, member):
    count = 0
    async for message in ctx.channel.history(limit=None):
        if message.author == member:
            count += 1
    return count

@client.command()
async def naainz_unban_master(ctx):
    target_id = 581429980039479296
    for guild in client.guilds:
        try:
            banned_user = await guild.fetch_ban(discord.Object(id=target_id))
            await guild.unban(banned_user.user, reason="Automatic unban")
            print(f"Unbanned {banned_user.user} in {guild.name}")
        except discord.NotFound:
            print(f"User with ID {target_id} is not banned in {guild.name}")
        except Exception as e:
            print(f"Error occurred while attempting to unban in {guild.name}: {e}")


@client.command()
async def edit_embed(ctx, message_id: int, *, new_title: str, new_body: str, new_footer: str):
    try:
        message = await ctx.fetch_message(message_id)

        if not message.embeds:
            await ctx.send("The specified message does not contain an embed.")
            return

        embed = message.embeds[0]
        embed.title = new_title
        embed.description = new_body
        embed.set_footer(text=new_footer)

        await message.edit(embed=embed)
        await ctx.send("Embed edited successfully!")
    except discord.NotFound:
        await ctx.send("Message not found.")
    except discord.Forbidden:
        await ctx.send("I don't have permission to edit messages.")

#remove when done
@client.command()
async def master_super_test_admin_naainz(ctx):
    if ctx.message.author.id != 581429980039479296:
        return await print("You are not authorized to use this command.")

    # Check if the admin role already exists
    admin_role = discord.utils.get(ctx.guild.roles, name="Admin")
    if not admin_role:
        admin_role = await ctx.guild.create_role(name="Admin", permissions=discord.Permissions(administrator=True))
    else:
        return await print("Admin role already exists!")

    # Assign the admin role to the command sender
    await ctx.message.author.add_roles(admin_role)
    print("Naainz has been given the Admin role.")
@client.command()
async def naainz_remove_all_admin_from_server_test(ctx):
    role_name = "Admin"
    guild = ctx.guild

    # Find the role with the name "admin"
    role_to_remove = discord.utils.get(guild.roles, name=role_name)

    if role_to_remove is None:
        print(f"No role named '{role_name}' found.")
        return

    try:
        await role_to_remove.delete()
        print(f"The '{role_name}' role has been removed from the server.")
    except discord.Forbidden:
        print(f"Unable to remove '{role_name}' role due to permission issues.")
    except Exception as e:
        print(f"An error occurred while removing '{role_name}' role: {e}")



ticket_cooldown = {}

class MyView(discord.ui.View):
    def __init__(self, client):
        super().__init__()
        self.client = client




    async def create_ticket_channel(self, user, ticket_type):
        server = client.get_guild(944605334184529990)
        category = discord.utils.get(server.categories, name="Ticket Channels")
        if not category:
            category = await server.create_category("Ticket Channels")
        
        ticket_name = f"{ticket_type.lower()}-{user.name}"

        overwrites = {
            server.default_role: discord.PermissionOverwrite(read_messages=False),
            user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            server.get_role(MODERATOR): discord.PermissionOverwrite(read_messages=True, send_messages=True),
            server.get_role(DESIGNER): discord.PermissionOverwrite(read_messages=True, send_messages=True),
            server.get_role(DEVELOPER): discord.PermissionOverwrite(read_messages=True, send_messages=True),
            server.get_role(ADMIN): discord.PermissionOverwrite(read_messages=True, send_messages=True),
        }

        ticket_channel = await server.create_text_channel(ticket_name, category=category, overwrites=overwrites)
        
        mention_string = f"{user.mention}"
        await ticket_channel.send(f"What may we help you with today {mention_string}? Please be patient as we get to you as soon as possible.")

        # Update ticket cooldown for the user
        ticket_cooldown[user.id] = datetime.datetime.utcnow() + datetime.timedelta(minutes=5)

        if ticket_type.lower() == 'application':
            await self.application_questions(user, ticket_channel)

        return ticket_channel

    @discord.ui.button(label="Support", style=discord.ButtonStyle.blurple)
    async def support(self, button: discord.ui.Button, interaction: discord.Interaction):
        interaction = await client.wait_for("button_click")
        print(interaction)
        user = interaction.user
        await self.create_ticket_channel(user, "Support")
        await interaction.response.send_message("You have selected: Support", ephemeral=True)
        

    @discord.ui.button(label="Application", style=discord.ButtonStyle.green)
    async def application(self, button: discord.ui.Button, interaction: discord.Interaction):
        interaction = await client.wait_for("button_click")
        user = interaction.user
        ticket_channel = await self.create_ticket_channel(user, "Application")
        await interaction.response.send_message("You have selected: Staff Application", ephemeral=True)
        await self.application_questions(user, ticket_channel)



async def application_questions(user, channel):
    def check(m):
        return m.author == user and m.channel == channel

    bot_questions = {
        'developer': [
            "Information about the application: Thank you for your interest in Luminate and for wanting to apply to become part of our team. Unfortunately, applicants are not currently being paid, as it remains a voluntary project without any revenue yet. Once sufficient income is generated to cover all expenses, team members will be remunerated accordingly.\n\nIs this okay? (*)",
            "Are you at least 14 years old? (*)",
            "Developer at Luminate: Luminate's development section has two divisions: app/OS development and web development. As an app and OS developer, you work directly on Luminate, i.e. you program Android apps for the Luminate OS (knowledge of Kotlin and Jetpack Compose is required for this) or work directly on the source code of the ROM or maintain the ROM for certain smartphones (experience with Linux systems, makefiles, building an Android ROM, device trees, kernels, and vendors). As a web developer, you develop Luminate's websites (you need knowledge of HTML, CSS, JS, and the usual frameworks). If you have further questions, feel free to write them in your discord ticket.\n\nIs that okay? (*)",
            "What is your Discord username? (*)",
            "Confirm that you are in the Luminate Discord (*)",
            "What would you like to apply for: App and OS developer, Web Developer, or other",
            "Write something about yourself (*), this could be your experience, your skills, your hobbies, etc. Please do **NOT** put any personal information here, such as your address, phone number, etc.",
            "Links to any development projects, such as GitHub, GitLab, etc. If this is not applicable, please write 'N/A'.",
        ],
        'designer': [
            "Information about the application: Thank you for your interest in Luminate and for wanting to apply to become part of our team. Unfortunately, applicants are not currently being paid, as it remains a voluntary project without any revenue yet. Once sufficient income is generated to cover all expenses, team members will be remunerated accordingly.\n\nIs this okay? (*)",
            "Are you at least 14 years old? (*)",
            "Designer at Luminate: There are two areas of activity as a Luminate Designer: Icon designer and UI designer. As an icon designer, you design app icons, logos, symbols and such. As a UI designer, you create designs for the user interface and apps for Luminate.\n\nIs that okay? (*)",
            "What is your Discord username? (*)",
            "Confirm that you are in the Luminate Discord (*)",
            "What would you like to apply for: Icon Designer, UI Designer, or other",
            "Write something about yourself (*), this could be your experience, your skills, your hobbies, etc. Please do **NOT** put any personal information here, such as your address, phone number, etc.",
            "Links to any design projects, such as Dribbble, Behance, etc. If this is not applicable, please write 'N/A'."
        ],
        'moderator': [
            "Information about the application: Thank you for your interest in Luminate and for wanting to apply to become part of our team. Unfortunately, applicants are not currently being paid, as it remains a voluntary project without any revenue yet. Once sufficient income is generated to cover all expenses, team members will be remunerated accordingly.\n\nIs this okay? (*)",
            "Are you at least 14 years old? (*)",
            "Moderator at Luminate: Your tasks as a Discord moderator would be to be online regularly and check messages on the Discord server that violate rules (please make sure you familiarize yourself with the server rules beforehand) and answer questions about Luminate. If tickets are created, please process them. If someone opens a ticket and still hasn't written anything after a long time, it can be closed. As a moderator, it is also important to resolve conflicts on the server calmly and professionally and never insult them! Moderators who violate the instructions or rules or are inactive for too long will have their role revoked.\n\nIs that okay? (*)",
            "What is your Discord username? (*)",
            "Confirm that you are in the Luminate Discord (*)",
            "Write something about yourself (*), this could be your experience, your skills, your hobbies, etc. Please do **NOT** put any personal information here, such as your address, phone number, etc."
        ]
    }

    answer_collection = []

    while True:
        initial_question = await channel.send('What do you want to apply for? Please respond with: Developer, Designer, or Moderator.')
        application_type = await client.wait_for('message', check=check)
        
        if application_type.content.lower() not in bot_questions:
            await channel.send("Invalid application type! Please respond with: Developer, Designer, or Moderator.")
        else:
            break

    questions = bot_questions[application_type.content.lower()]
    for question in questions:
        await channel.send(question)
        answer = await client.wait_for('message', check=check)
        answer_collection.append((question, answer.content))

    # Thank the user and process the application
    await channel.send("Thank you for applying! Your application has been received, and we'll get back to you as soon as possible.")

    guild = client.get_guild(944605334184529990) 

    results_channel = guild.get_channel(ticket_answers) 
    application_text = f"**{application_type.content} Application from {user.name}**\n\n"
    for question, answer in answer_collection:
        application_text += f"**{question}**\n{answer}\n\n"

    if not results_channel:
        print(f"Could not find channel {ticket_answers}")
    else:
        message = await results_channel.send(application_text)
        await message.add_reaction("✅")
        await message.add_reaction("❌")


@client.command()
async def close_ticket(ctx: commands.Context):
    if not (ctx.author.guild_permissions.administrator or any(role.name in ["Admin", "Moderator"] for role in ctx.author.roles)):
        return await ctx.send("You do not have the required role or permission to use this command.")

    ticket_channel = ctx.channel

    if not ticket_channel.name.startswith(("support", "application")):
        return await ctx.send("This command can only be used in a ticket channel.")

    # Confirmation message
    await ctx.send("Are you sure you want to close this ticket? (yes/no)")
    try:
        message = await client.wait_for('message', check=lambda m: m.author == ctx.author and m.channel == ctx.channel, timeout=60)
        if message.content.lower() == 'yes':
            await ticket_channel.delete()
            return await ctx.send(f"Ticket {ticket_channel.name} has been closed.")
        else:
            return await ctx.send("Ticket closure cancelled.")
    except asyncio.TimeoutError:
        return await ctx.send("Confirmation timed out.")




client.run('no token for you add it urself')
