from discord.ext import commands
from discord import app_commands, Interaction
import discord
import os
import random

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BACON_PATH = os.path.join(BASE_DIR, "assets", "bacon", "bacon.mp4")

FRASES = [
    "Chama o porco da Tele Sena, auditório! 🐷",
    "Olha o porco da Tele Sena aí, minha gente!",
    "Quem quer bacon? Só se for da Tele Sena!",
    "Ê auditório, segura o porquinho!",
]

class Bacon(commands.Cog):
    """Solta o vídeo do porco da Tele Sena."""

    def __init__(self, bot):
        self.bot = bot

    # !!bacon
    @commands.command(
        name="bacon",
        help="Solta o vídeo do porco da Tele Sena! Ex: !!bacon"
    )
    async def bacon(self, ctx):
        if not os.path.exists(BACON_PATH):
            await ctx.send("O vídeo do porco não foi encontrado, auditório!")
            return
        frase = random.choice(FRASES)
        await ctx.send(frase)
        await ctx.send(file=discord.File(BACON_PATH))

    # /bacon
    @app_commands.command(
        name="bacon",
        description="Solta o vídeo do porco da Tele Sena!"
    )
    async def slash_bacon(self, interaction: Interaction):
        if not os.path.exists(BACON_PATH):
            await interaction.response.send_message("O vídeo do porco não foi encontrado, auditório!")
            return
        frase = random.choice(FRASES)
        await interaction.response.send_message(frase)
        await interaction.followup.send(file=discord.File(BACON_PATH))

async def setup(bot):
    await bot.add_cog(Bacon(bot))
