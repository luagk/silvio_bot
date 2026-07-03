from discord.ext import commands
from discord import app_commands, Interaction
import discord
import os
import random

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CAMINHO_MELANCIAS = os.path.join(BASE_DIR, "assets", "melancia")

class Melancia(commands.Cog):
    """Solta uma bela melancia, igual o Silvio faria."""

    def __init__(self, bot):
        self.bot = bot

    def pega_melancia_aleatoria(self):
        arquivos = [arq for arq in os.listdir(CAMINHO_MELANCIAS) if arq.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".gif"))]
        if not arquivos:
            return None
        return os.path.join(CAMINHO_MELANCIAS, random.choice(arquivos))

    @commands.command(
        name="melancia",
        help="Veja que bela melancia! (envia imagem aleatória)"
    )
    async def melancia(self, ctx):
        caminho = self.pega_melancia_aleatoria()
        if caminho:
            await ctx.send(content="Veja que bela melancia!", file=discord.File(caminho))
        else:
            await ctx.send("Não achei nenhuma melancia, auditório! :(")

    @app_commands.command(
        name="melancia",
        description="Veja que bela melancia! (envia imagem aleatória)"
    )
    async def melancia_slash(self, interaction: Interaction):
        caminho = self.pega_melancia_aleatoria()
        if caminho:
            await interaction.response.send_message(
                content="Veja que bela melancia!", file=discord.File(caminho)
            )
        else:
            await interaction.response.send_message("Não achei nenhuma melancia, auditório! :(")

async def setup(bot):
    await bot.add_cog(Melancia(bot))
