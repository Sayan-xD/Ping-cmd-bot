import discord
from discord.ext import commands

# Intents enable karo
intents = discord.Intents.default()
intents.message_content = True   # zaroori hai prefix commands ke liye

# Bot banate hain
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.command()
async def ping(ctx):
    latency = round(bot.latency * 1000)  # convert to ms
    await ctx.send(f"🏓 Pong! `{latency}ms`")

# 👇 Yahan apna token dalo (sirf test ke liye)
bot.run("YOUR_TOKEN_HERE")
