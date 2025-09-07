# cogs/moderation.py
from discord.ext import commands
import discord

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx, member: discord.Member, *, reason=None):
        await member.ban(reason=reason)
        await ctx.send(f"🔨 {member.mention} a été banni.")

    @commands.command()
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member, *, reason=None):
        await member.kick(reason=reason)
        await ctx.send(f"👢 {member.mention} a été expulsé.")

    @commands.command()
    @commands.has_permissions(manage_messages=True)
    async def warn(self, ctx, member: discord.Member, *, reason="Aucune raison donnée"):
        log_channel = self.bot.get_channel(self.bot.config["log_channel_id"])
        if log_channel:
            await log_channel.send(
                f"⚠️ **Avertissement** : {member.mention} | Raison : {reason} | Par {ctx.author}"
            )
        await ctx.send(f"✅ {member.mention} a été averti.")

    @commands.command()
    async def setup(self, ctx):
        embed = discord.Embed(
            title="🔧 AutoMod Bot – Configuration",
            description=(
                "Ce bot permet de modérer automatiquement votre serveur.\n\n"
                "Fonctionnalités :\n"
                "• Mots interdits\n"
                "• Anti-spam\n"
                "• Logs de modération\n\n"
                "Configurer les règles dans `config/settings.json`."
            ),
            color=discord.Color.blue()
        )
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Moderation(bot))