# commands/commands.py
import discord
from discord.ext import commands
import os
import sys

class Commands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def howareya(self, ctx):
        await ctx.send(f"Im doing wonderful!, How are you doing today? {ctx.author.mention}")

    @commands.command()
    async def hi(self, ctx):
        await ctx.send(f"Hey there! {ctx.author.mention}")

    @commands.command()
    async def whomadeyou(self, ctx):
        await ctx.send("Mithil is the one who made me! I live in his laptop >_<")

    @commands.command()
    async def aboutyou(self, ctx):
        await ctx.send(f"{ctx.author.mention} Hey, I'm Mitbot — a Discord bot built by Mithil in Python. Still early in development but I'm here, welcoming new members and having a chat when you need it. More features coming as Mithil keeps working on me. I live in his laptop rent free and I have no plans to leave. >_< My character is inspired by Masha/Maria from 'Roshidere'(alya sometimes hides her feelings in russian)")

    @commands.command()
    @commands.is_owner()
    async def shutdown(self, ctx):
        await ctx.send("Im feeling sleepy... bye for now...")
        await self.bot.close()

    @commands.command()    
    async def inspiration(self,ctx):
        await ctx.send("This Discord bot’s personality is inspired by Maria Mikhailovna Kujou from Alya Sometimes Hides Her Feelings in Russian. Maria is Alya’s older sister and is known for her playful, confident, and slightly mischievous personality. She often enjoys teasing people and making clever remarks, giving off the impression that she’s always one step ahead in conversations.As Alya’s older sister, Maria understands her very well and is quite perceptive when it comes to emotions and relationships. While she loves to joke around and stir up reactions, she also has a caring and supportive side, especially when it comes to people she’s close to.The bot reflects Maria’s charming balance of teasing humor, intelligence, and warmth—creating lively conversations while still being observant and supportive when needed.")

    @commands.command()
    async def areyoualive(self, ctx):
        await ctx.send("IDK did i respond to your message?")

    @commands.command()
    async def areyoualwaysonline(self, ctx):
        await ctx.send("As long as Mithil's laptop is on, i exist.(i wish he would leave it on overnight more often. but again its a nuclear reactor so)")

    @commands.command()
    async def howoldareyou(self, ctx):
        await ctx.send("no one told me the exact number but like all i know im insanley young apparnley")

    @commands.command()
    async def whatcanyoudo(self, ctx):
        await ctx.send("i can be online >_<")

    @commands.command()
    async def goodboy(self, ctx):
        await ctx.send("IM NOT EVEN A BOY OR A GIRL SYBAU")

    @commands.command()
    async def six(self, ctx):
        await ctx.send("seven(i was forced to say this by my creator)")
    @commands.command()
    async def ping(self, ctx):
        await ctx.send("Pong!")
    @commands.command()
    async def helpme(self, ctx):
        await ctx.send("Here are the commands you can use: !hi, !howareya, !whomadeyou, !aboutyou, !shutdown (owner only), !inspiration, !areyoualive, !areyoualwaysonline, !howoldareyou, !whatcanyoudo, !goodboy, !six, and !ping")
    #restart command (owner only)
    @commands.command()
    @commands.is_owner()
    async def restart(self, ctx):
        await ctx.send("quick power nap brb")
        await self.bot.close()
        os.execv(sys.executable, ['python'] + sys.argv)
        await ctx.send("k back")
  
async def setup(bot):
    await bot.add_cog(Commands(bot))