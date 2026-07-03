from discord.ext import commands
import random
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FRASES_PATH  = os.path.join(BASE_DIR, "assets", "mencao", "mencao.txt")

def carregar_frases():
    if not os.path.exists(FRASES_PATH):
        return ["Ma ôee, fala comigo auditório!"]
    with open(FRASES_PATH, "r", encoding="utf-8") as f:
        linhas = [l.strip() for l in f if l.strip()]
    return linhas or ["Ma ôee, fala comigo auditório!"]

class SilvioMencao(commands.Cog):
    """Responde quando é mencionado."""

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return
        if self.bot.user in message.mentions:
            frases = carregar_frases()
            frase = random.choice(frases)
            await message.channel.send(frase)

async def setup(bot):
    await bot.add_cog(SilvioMencao(bot))
