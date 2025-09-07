# cogs/events.py
from discord.ext import commands
import discord

class Events(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.bot.config = {}  # sera remplacé dans bot.py
        self.message_history = {}  # anti-spam temporaire

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return

        # Charger config
        config = self.bot.config

        # Vérifier les mots interdits
        content_lower = message.content.lower()
        for word in config["banned_words"]:
            if word in content_lower:
                await message.delete()
                log_channel = self.bot.get_channel(config["log_channel_id"])
                if log_channel:
                    await log_channel.send(
                        f"🚫 **Mot interdit détecté** : {message.author.mention} voulait dire : `{message.content}`"
                    )
                return

        # Anti-spam basique
        author_id = message.author.id
        now = discord.utils.utcnow().timestamp()

        if author_id not in self.message_history:
            self.message_history[author_id] = []

        # Nettoyer les anciens messages (plus vieux que 5 sec)
        self.message_history[author_id] = [
            t for t in self.message_history[author_id] if now - t < 5
        ]

        self.message_history[author_id].append(now)

        if len(self.message_history[author_id]) > config["max_messages_per_second"]:
            await message.channel.send(
                f"⚠️ {message.author.mention}, calme-toi ! Pas de spam ici.", delete_after=5
            )
            await message.delete()

async def setup(bot):
    cog = Events(bot)
    bot.config = bot.config  # passer la config
    await bot.add_cog(cog)