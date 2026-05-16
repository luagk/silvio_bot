import discord
from discord.ext import commands, tasks
from toggle_utils import is_func_enabled
import os
import random
import asyncio

class InvasorCall(commands.Cog, name="Invasor"):
    """
    De tempos em tempos, invade uma call do servidor, toca um áudio aleatório e sai!
    """

    def __init__(self, bot):
        self.bot = bot
        self.ffmpeg_path = "ffmpeg"
        self.audio_folder = "assets/audio"
        # NUNCA inicie o loop aqui! Ele será iniciado no setup!
        # self.invasor_task.start()  <-- REMOVIDO!

    @tasks.loop(minutes=45)
    async def invasor_task(self):
        await self.bot.wait_until_ready()
        # Checar o toggle para cada servidor:
        guilds = self.bot.guilds
        for guild in guilds:
            if not is_func_enabled(guild.id, 'invasor'):
                continue  # pula esse servidor!

            canais_com_gente = [vc for vc in guild.voice_channels if len(vc.members) > 0]
            if not canais_com_gente:
                continue

            canal_escolhido = random.choice(canais_com_gente)
            arquivos = [f for f in os.listdir(self.audio_folder) if f.endswith('.mp3')]
            if not arquivos:
                print("Nenhum áudio encontrado!")
                return

            arquivo = random.choice(arquivos)
            audio_path = os.path.join(self.audio_folder, arquivo)
            print(f"Invasor de call ativado: {canal_escolhido.name}, áudio: {arquivo}")

            try:
                vc = await canal_escolhido.connect()
            except discord.errors.ClientException:
                print(f"Já estou em um canal no servidor {guild.name}")
                continue

            vc.stop()
            vc.play(discord.FFmpegPCMAudio(audio_path, executable=self.ffmpeg_path))
            while vc.is_playing():
                await asyncio.sleep(1)
            await vc.disconnect()

    @invasor_task.before_loop
    async def before_invasor(self):
        print("Iniciando invasor_task...")
        await self.bot.wait_until_ready()

    @commands.command(
        help="Força o invasor a atacar agora! (admin apenas)"
    )
    @commands.has_permissions(administrator=True)
    async def invadir(self, ctx):
        """Força o bot a invadir uma call agora mesmo."""
        await ctx.send("Convocando invasor de call!")
        await self.invasor_task()  # Executa manualmente

# =============================
# SETUP CORRIGIDO! Inicie o loop aqui:
# =============================
async def setup(bot):
    cog = InvasorCall(bot)
    await bot.add_cog(cog)
    # Inicie o loop SÓ se não estiver rodando ainda!
    if not cog.invasor_task.is_running():
        cog.invasor_task.start()
