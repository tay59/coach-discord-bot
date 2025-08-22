import discord
from discord.ext import commands

# Mets ici ton token (ne le partage jamais)
TOKEN = "TON_TOKEN_ICI"

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} est connecté !")

@bot.command()
async def hello(ctx):
    await ctx.send("Salut ! Je suis ton coach 🤖")

bot.run(TOKEN)
