from discord.ext import commands
from discord import app_commands, Interaction
import random
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FARPAS_PATH  = os.path.join(BASE_DIR, "assets", "farpas", "farpas.txt")

def carregar_farpas():
    if not os.path.exists(FARPAS_PATH):
        return ["Silvio ficou sem palavras..."]
    with open(FARPAS_PATH, "r", encoding="utf-8") as f:
        linhas = [l.strip() for l in f if l.strip()]
    return linhas or ["Silvio ficou sem palavras..."]

class Farpas(commands.Cog):
    """Solta uma farpa clássica do Silvio ou SBT."""

    def __init__(self, bot):
        self.bot = bot

    # !!farpas
    @commands.command(
        name="farpas",
        help="Receba uma alfinetada clássica do Silvio ou do SBT. Ex: !!farpas"
    )
    async def farpas(self, ctx):
        frases = carregar_farpas()
        frase = random.choice(frases)
        await ctx.send(f"🔪 {frase}")

    # /farpas
    @app_commands.command(
        name="farpas",
        description="Receba uma alfinetada clássica do Silvio ou do SBT!"
    )
    async def slash_farpas(self, interaction: Interaction):
        frases = carregar_farpas()
        frase = random.choice(frases)
        await interaction.response.send_message(f"🔪 {frase}")

async def setup(bot):
    await bot.add_cog(Farpas(bot))
