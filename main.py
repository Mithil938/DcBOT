import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

#tells the bot where to get token to load env
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

#enables intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True #needed for member join

bot = commands.Bot(command_prefix="!", intents=intents)
wlc_channel_name="general"

@bot.event
async def on_ready():
    await bot.load_extension("commands.commands")  # ✅ loads commands/commands.py
    activity = discord.Game(name="Waiting for Roshidere Season 2")#edit to change 
    await bot.change_presence(status=discord.Status.idle, activity=activity)#or online ,idle,dnd,or invis
    print(f'bot is online and logged into {bot.user} ')

    channel = discord.utils.get(bot.get_all_channels(), name="general")  # change to your channel name
    if channel:
        await channel.send("im backkk")

#welcome/goodbye messages
@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name=wlc_channel_name)
    if channel:
        await channel.send(f'Welcome to the server!,{member.mention}! Glad to have you here!')

@bot.event
async def on_member_leave(member):
    channel = discord.utils.get(member.guild.text_channels, name=wlc_channel_name)
    if channel:
        await channel.send(f'{member.mention} has left the server... goodbye...')

#----MUTE SYSTEM----
@bot.command()
@commands.has_permissions(manage_roles=True)
async def mute(ctx, member: discord.Member, *,reason="n/a"):
    muted_role = discord.utils.get(ctx.guild.roles, name="Timeout")
    #if timeout role dosnent exist 
    if not muted_role:
        muted_role = await ctx.guild.create_role(name="Timeout")
        for channel in ctx.guild.channels:
            await channel.set_permissions(muted_role, send_messages=False, speak=False, connect=False)
        await ctx.send(f'Muterole has been made cuz it didnt')
    await member.add_roles(muted_role,reason=reason)
    await ctx.send(f"{member.mention}has been put on Timeout. Reason for Timeout:{reason}")

@bot.command()
@commands.has_permissions(manage_roles=True)
async def unmute(ctx, member: discord.Member):
    muted_role = discord.utils.get(ctx.guild.roles,name="Timeout")

    if muted_role in member.roles:
        await member.remove_roles(muted_role)
        await ctx.send(f"{member.mention}Has had their Timeout removed")
    else:
        await ctx.send(f"{member.mention}isnt even muted to begin with silly...")

#error msg for missing perms 
@mute.error
async def mute_error(ctx,error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Thy do not have the priviliges to unmute or mute members")

#set responses (i need more)

bot.run(TOKEN)
