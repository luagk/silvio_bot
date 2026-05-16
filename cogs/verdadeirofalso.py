from discord.ext import commands
from discord import app_commands, Interaction
import random

class VerdadeiroFalso(commands.Cog):
    """Comando que responde aleatoriamente Verdadeiro ou Falso."""

    def __init__(self, bot):
        self.bot = bot

    # Comando clássico (!!vf)
    @commands.command(
        name="vf",
        help="Pergunte qualquer coisa e o Silvio responde Verdadeiro ou Falso. Ex: !!vf O Silvio Santos já foi presidente?"
    )
    async def vf(self, ctx, *, pergunta: str = None):
        if not pergunta:
            await ctx.send("Faça sua pergunta! Exemplo: !!vf O baú existe mesmo?")
            return
        resposta = random.choice(["Verdadeiro!", "Falso!"])
        await ctx.send(f"🧙‍♂️ Pergunta: **{pergunta}**\nSilvio responde: {resposta}")

    # Slash command (/vf)
    @app_commands.command(
        name="vf",
        description="Pergunte qualquer coisa e o Silvio responde Verdadeiro ou Falso!"
    )
    async def slash_vf(self, interaction: Interaction, pergunta: str):
        resposta = random.choice(["Verdadeiro!", "Falso!"])
        await interaction.response.send_message(
            f"🧙‍♂️ Pergunta: **{pergunta}**\nSilvio responde: {resposta}"
        )

async def setup(bot):
    await bot.add_cog(VerdadeiroFalso(bot))
