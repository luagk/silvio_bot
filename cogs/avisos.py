import discord
from discord.ext import commands
import os

class Avisos(commands.Cog, name="Avisos"):
    def __init__(self, bot):
        self.bot = bot
        self.canal_id = 1401040031673749585  # ID do canal de avisos

    @commands.Cog.listener()
    async def on_ready(self):
        # Só executa se existir changelog.txt
        changelog_path = "changelog.txt"
        if os.path.exists(changelog_path):
            with open(changelog_path, "r", encoding="utf-8") as f:
                mensagem = f.read()
            canal = self.bot.get_channel(self.canal_id)
            if canal and mensagem.strip():
                await canal.send(mensagem)
            try:
                os.remove(changelog_path)
            except Exception as e:
                print(f"Erro ao apagar changelog.txt: {e}")

async def setup(bot):
    await bot.add_cog(Avisos(bot))
