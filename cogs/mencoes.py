from discord.ext import commands
import random

FRASES_MENCAO = [
    "Quem quer dinheiro, auditório?",
    "Ma oeee, fala comigo!",
    "Olha o Silvio aqui, auditório!",
    "Pode perguntar, auditório!",
    "Estou pronto para o show do milhão!",
    "Chama o Roque!",
    "Ma você quer o baú ou o prêmio surpresa?",
    "Eu só acredito vendo!",
    "Você veio de Osasco, auditório?",
]

class SilvioMenção(commands.Cog):
    """Responde quando é mencionado."""

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        # Ignora se for do próprio bot
        if message.author.bot:
            return
        # Responde só se for mencionado
        if self.bot.user in message.mentions:
            frase = random.choice(FRASES_MENCAO)
            await message.channel.send(f"{frase}")

async def setup(bot):
    await bot.add_cog(SilvioMenção(bot))
