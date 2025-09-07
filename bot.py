# bot.py
import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
import json

# Charger les variables d'environnement
load_dotenv()

# Charger la configuration
with open('config/settings.json', 'r') as f:
    config = json.load(f)

# Configuration du bot
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix=config["prefix"], intents=intents)

# Charger les cogs
@bot.event
async def on_ready():
    print(f'✅ {bot.user} est en ligne !')
    await bot.load_extension('cogs.moderation')
    await bot.load_extension('cogs.events')
    await bot.tree.sync()  # Pour les commandes slash (optionnel)

# Commande de test
@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong ! Le bot est opérationnel.")

# Lancer le bot
if __name__ == "__main__":
    bot.run(os.getenv("DISCORD_TOKEN"))