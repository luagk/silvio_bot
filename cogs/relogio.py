from discord.ext import commands
from discord import app_commands, Interaction
import discord
import os
import random
import datetime
import pytz

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
VIDEOS_PATH  = os.path.join(BASE_DIR, "assets", "relogio")

def encontrar_videos_hora(hora):
    """Busca todos vídeos de uma determinada hora."""
    files = []
    for file in os.listdir(VIDEOS_PATH):
        if file.startswith(f"{hora:02d}h") and file.endswith(".mp4"):
            files.append(os.path.join(VIDEOS_PATH, file))
    return files

def todas_horas_videos():
    """Cria um dict hora:[videos] para busca rápida."""
    horas = {}
    for h in range(24):
        horas[h] = encontrar_videos_hora(h)
    return horas

class SilvioHora(commands.Cog):
    """Responde a hora com vídeos do Silvio."""

    def __init__(self, bot):
        self.bot = bot
        self.horas_videos = todas_horas_videos()

    # !!hora
    @commands.command(
        name="hora",
        help="Silvio responde com o vídeo mais próximo do horário atual."
    )
    async def hora(self, ctx):
        await self.enviar_hora(ctx.channel)

    # /hora
    @app_commands.command(
        name="hora",
        description="Silvio responde com o vídeo mais próximo do horário atual."
    )
    async def slash_hora(self, interaction: Interaction):
        await interaction.response.defer()
        await self.enviar_hora(await interaction.channel.send)

    async def enviar_hora(self, channel):
        now = datetime.datetime.now(pytz.timezone("America/Sao_Paulo"))
        hora = now.hour
        videos = self.horas_videos.get(hora, [])
        if not videos:
            # pega o mais próximo anterior
            for h in range(hora - 1, -1, -1):
                if self.horas_videos[h]:
                    videos = self.horas_videos[h]
                    break
            if not videos:
                await channel.send("Não encontrei vídeo do Silvio pra esse horário, auditório!")
                return
        video = random.choice(videos)
        await channel.send(f"Agora são {hora:02d} horas, auditório!")
        await channel.send(file=discord.File(video))

    
    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return
        if self.bot.user in message.mentions:
            txt = message.content.lower()
            if "que horas" in txt:
                if "em " in txt and "brasil" not in txt:
                    hora_aleatoria = random.randint(0, 23)
                    videos = self.horas_videos.get(hora_aleatoria, [])
                    if videos:
                        video = random.choice(videos)
                        await message.channel.send("Silvio responde com o horário... internacional! 🎬")
                        await message.channel.send(file=discord.File(video))
                        return
                await self.enviar_hora(message.channel)

async def setup(bot):
    await bot.add_cog(SilvioHora(bot))
