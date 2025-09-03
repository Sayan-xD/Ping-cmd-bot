import discord
from discord.ext import commands

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.command()
async def ping(ctx):
    latency = round(bot.latency * 1000)  # latency in ms
    await ctx.send(f"🏓 Pong! `{latency}ms`")

bot.run("MTM5NjgyMDM2OTk4NTUwNzQ3OQ.GFa1Qi.c8hWyPAXezbGBFmkZRtoLoC8QyJd6Jln7gvC8k")
