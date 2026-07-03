import discord
from discord.ext import commands, tasks
from toggle_utils import is_func_enabled
import os
import random
import asyncio

class LucasCall(commands.Cog, name="Lucas"):
    """
    O Lucas invade uma call aleatória do servidor, toca um áudio misterioso e sai!
    """

    def __init__(self, bot):
        self.bot = bot

        # Caminho cross-platform para ffmpeg
        self.ffmpeg_path = "ffmpeg"  # usa o ffmpeg do sistema (Windows/Mac/Linux)

        # Caminho relativo para a pasta de áudio
        #base_path = os.path.dirname(__file__)  # pega a pasta onde este arquivo Python está
        #self.audio_folder = os.path.join(base_path, "assets", "lucas")
        BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        self.audio_folder = os.path.join(BASE_DIR, "assets", "lucas")

        

        # Teste rápido para ver se a pasta existe
        if not os.path.exists(self.audio_folder):
            raise FileNotFoundError(f"Pasta de áudio não encontrada: {self.audio_folder}")

    @tasks.loop(minutes=60)
    async def lucas_task(self):
        await self.bot.wait_until_ready()
        guilds = self.bot.guilds
        for guild in guilds:
            if not is_func_enabled(guild.id, 'lucas'):
                continue  # Pula esse servidor se estiver desligado!

            canais_com_gente = [vc for vc in guild.voice_channels if len(vc.members) > 0]
            if not canais_com_gente:
                continue

            canal_escolhido = random.choice(canais_com_gente)
            arquivos = [f for f in os.listdir(self.audio_folder) if f.endswith('.mp3') or f.endswith('.wav')]
            if not arquivos:
                print("Nenhum áudio do Lucas encontrado!")
                return

            arquivo = random.choice(arquivos)
            audio_path = os.path.join(self.audio_folder, arquivo)
            print(f"Lucas invasor: canal {canal_escolhido.name}, áudio: {arquivo}")

            try:
                vc = await canal_escolhido.connect()
            except discord.errors.ClientException:
                print(f"Já estou em um canal no servidor {guild.name}")
                continue

            # Mensagem misteriosa antes de tocar o áudio!
            texto_misterioso = random.choice([
                "⚡ Silvio diz: Sinto uma presença estranha na call... será o Lucas?",
                "👀 Silvio avisa: Alguém misterioso chegou no auditório...",
                "🤫 Silvio cochicha: Quem está aí? Lucas, é você?",
                "🕵️ Silvio Santos: Auditório, prepare-se... O LUCAS está entre nós!",
                "🎩 Silvio Santos: Ele apareceu... É o Lucas?!"
            ])
            for channel in guild.text_channels:
                try:
                    await channel.send(texto_misterioso)
                    break
                except:
                    continue

            vc.stop()
            vc.play(discord.FFmpegPCMAudio(audio_path, executable=self.ffmpeg_path))
            while vc.is_playing():
                await asyncio.sleep(1)
            await vc.disconnect()

    @lucas_task.before_loop
    async def before_lucas(self):
        print("Iniciando lucas_task...")
        await self.bot.wait_until_ready()

    @commands.command(
        help="Invoca o Lucas para invadir uma call agora mesmo! (admin apenas)"
    )
    @commands.has_permissions(administrator=True)
    async def lucas(self, ctx):
        """Força o Lucas a invadir uma call misteriosamente."""
        await ctx.send("Chamando o Lucas... Será que ele aparece?")
        await self.lucas_task()  # Executa manualmente

async def setup(bot):
    cog = LucasCall(bot)
    await bot.add_cog(cog)
    if not cog.lucas_task.is_running():
        cog.lucas_task.start()