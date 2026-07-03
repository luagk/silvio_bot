'''import discord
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
'''

import discord
from discord.ext import commands, tasks
from toggle_utils import is_func_enabled
import os
import random
import asyncio
import traceback
import sys

class InvasorCall(commands.Cog, name="Invasor"):
    """
    De tempos em tempos, invade uma call do servidor, toca um áudio aleatório e sai!
    """

    def __init__(self, bot):
        self.bot = bot
        self.ffmpeg_path = "/opt/homebrew/bin/ffmpeg" 
        self.base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        self.audio_folder = os.path.join(self.base_dir, "assets", "audio")
        self.lock = asyncio.Lock()

    @tasks.loop(minutes=45)
    async def invasor_task(self):
        await self.bot.wait_until_ready()
        
        if self.lock.locked():
            print("[LOG-DIAGNOSTICO] Trava 'Lock' ativa. Uma invasão já está rodando.")
            return

        async with self.lock:
            guilds = self.bot.guilds
            for guild in guilds:
                if not is_func_enabled(guild.id, 'invasor'):
                    continue  

                canais_com_gente = [vc for vc in guild.voice_channels if len(vc.members) > 0]
                if not canais_com_gente:
                    continue

                canal_escolhido = random.choice(canais_com_gente)
                
                # Validação de arquivo básica
                if not os.path.exists(self.audio_folder):
                    print(f"[LOG-DIAGNOSTICO] ERRO: Pasta não existe: {self.audio_folder}")
                    continue

                arquivos = [f for f in os.listdir(self.audio_folder) if f.endswith('.mp3')]
                if not arquivos:
                    print(f"[LOG-DIAGNOSTICO] ERRO: Nenhum MP3 em {self.audio_folder}")
                    continue

                arquivo = random.choice(arquivos)
                audio_path = os.path.join(self.audio_folder, arquivo)
                
                print("\n" + "="*50)
                print(f"[LOG-DIAGNOSTICO] INICIANDO SESSÃO DE INVASÃO")
                print(f"-> Servidor: {guild.name} (ID: {guild.id})")
                print(f"-> Canal Alvo: {canal_escolhido.name}")
                print(f"-> Arquivo de Áudio: {audio_path}")
                print(f"-> FFmpeg path: {self.ffmpeg_path} (Existe? {os.path.exists(self.ffmpeg_path)})")
                print("="*50)

                # Derruba fantasmas antigos
                if guild.voice_client:
                    print("[LOG-DIAGNOSTICO] Removendo voice_client fantasma detectado na guilda...")
                    try:
                        await guild.voice_client.disconnect(force=True)
                        await asyncio.sleep(1)
                    except Exception as fe:
                        print(f"[LOG-DIAGNOSTICO] Falha ao limpar fantasma: {fe}")

                vc = None
                print("[LOG-DIAGNOSTICO] Tentando executar canal_escolhido.connect()...")
                try:
                    vc = await canal_escolhido.connect(timeout=15.0, reconnect=False)
                    print(f"[LOG-DIAGNOSTICO] Sucesso bruto no .connect(). Instância criada: {vc}")
                except discord.errors.ClientException as ce:
                    print(f"[LOG-DIAGNOSTICO] ClientException capturada no connect: {ce}")
                    traceback.print_exc()
                    continue
                except BaseException as be:
                    print(f"[LOG-DIAGNOSTICO] FALHA CRÍTICA DE SISTEMA NO CONNECT (BaseException): {type(be).__name__} - {be}")
                    traceback.print_exc()
                    continue

                try:
                    # Estabilização interna do Handshake do Discord
                    print("[LOG-DIAGNOSTICO] Entrando no loop de checagem de Handshake de voz...")
                    for i in range(1, 11):
                        status_local = vc.is_connected() if vc else False
                        bot_voice = guild.voice_client
                        status_global = bot_voice.is_connected() if bot_voice else False
                        print(f"   -> Checagem #{i}: Local conectado={status_local} | Global conectado={status_global}")
                        if status_local and status_global:
                            print("[LOG-DIAGNOSTICO] Gateway deu sinal VERDE para transmissão!")
                            break
                        await asyncio.sleep(0.5)

                    if not vc.is_connected():
                        print("[LOG-DIAGNOSTICO] ERRO: Abortando. O bot entrou na call, mas o status interno ficou OFFLINE.")
                        continue

                    # Configuração das Streams de Áudio
                    FFMPEG_OPTIONS = {
                        'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
                        'options': '-vn -acodec pcm_s16le -ar 48000 -ac 2'
                    }
                    
                    print("[LOG-DIAGNOSTICO] Criando instância do FFmpegPCMAudio...")
                    audio_source = discord.FFmpegPCMAudio(
                        audio_path, 
                        executable=self.ffmpeg_path,
                        **FFMPEG_OPTIONS
                    )
                    
                    print("[LOG-DIAGNOSTICO] Aplicando pausa de 1s para estabilização de buffers...")
                    await asyncio.sleep(1.0)
                    
                    print("[LOG-DIAGNOSTICO] Disparando vc.play(audio_source)...")
                    vc.play(audio_source)
                    print(f"[LOG-DIAGNOSTICO] vc.play executado. Status tocando inicial: {vc.is_playing()}")
                    
                    # Monitoramento de reprodução frame a frame
                    segundos_passados = 0
                    while vc.is_playing():
                        await asyncio.sleep(0.5)
                        segundos_passados += 0.5
                        if int(segundos_passados * 2) % 4 == 0: # Printa a cada 2 segundos para não poluir
                            print(f"   -> Bot transmitindo pacotes de áudio há {segundos_passados}s...")
                    
                    print(f"[LOG-DIAGNOSTICO] O fluxo de áudio terminou de rodar. Tempo total: {segundos_passados}s")
                        
                except BaseException as e:
                    print(f"\n[LOG-DIAGNOSTICO] EXCEÇÃO PEGA DURANTE REPRODUÇÃO/STREAM:")
                    print(f"Tipo: {type(e).__name__} | Detalhes: {e}")
                    traceback.print_exc(file=sys.stdout)
                finally:
                    print("[LOG-DIAGNOSTICO] Iniciando bloco 'finally' de desconexão...")
                    if vc:
                        try:
                            print(f"[LOG-DIAGNOSTICO] Forçando encerramento de conexões UDP/Websockets da call...")
                            await vc.disconnect(force=True)
                            print("[LOG-DIAGNOSTICO] Desconectado com sucesso.")
                        except Exception as de:
                            print(f"[LOG-DIAGNOSTICO] Erro ignorado ao tentar desconectar: {de}")
                    print("[LOG-DIAGNOSTICO] FIM DA RODADA DE INVASÃO.\n" + "="*50)
                    await asyncio.sleep(1.5)

    @invasor_task.before_loop
    async def before_invasor(self):
        print("[LOG-DIAGNOSTICO] Ingressando no loop de inicialização nativa...")
        await self.bot.wait_until_ready()

    @commands.command()
    @commands.has_permissions(administrator=True)
    async def invadir(self, ctx):
        if self.lock.locked():
            await ctx.send("O invasor já está em ação!")
            return
        await ctx.send("Convocando varredura de diagnóstico do invasor!")
        await self.invasor_task()  

async def setup(bot):
    cog = InvasorCall(bot)
    await bot.add_cog(cog)
    if not cog.invasor_task.is_running():
        cog.invasor_task.start()


'''
import discord
from discord.ext import commands, tasks
from toggle_utils import is_func_enabled
import os
import random
import asyncio
import traceback

class InvasorCall(commands.Cog, name="Invasor"):
    """
    De tempos em tempos, invade uma call do servidor, toca um áudio aleatório e sai!
    """

    def __init__(self, bot):
        self.bot = bot
        
        # --- CAMINHO DO FFMPEG NO MAC (HOMEBREW) ---
        self.ffmpeg_path = "/opt/homebrew/bin/ffmpeg" 
        
        # --- CAMINHO DINÂMICO DOS ÁUDIOS ---
        self.base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        self.audio_folder = os.path.join(self.base_dir, "assets", "audio")
        
        # --- TRAVA DE CONCORRÊNCIA ---
        self.lock = asyncio.Lock()

    @tasks.loop(minutes=45)
    async def invasor_task(self):
        await self.bot.wait_until_ready()
        
        # Se o bot já estiver no meio de uma invasão, ignora essa rodada para não bugar
        if self.lock.locked():
            print("[Invasor] Uma invasão já está em andamento. Pulando execução duplicada.")
            return

        async with self.lock:
            guilds = self.bot.guilds
            for guild in guilds:
                if not is_func_enabled(guild.id, 'invasor'):
                    continue  

                canais_com_gente = [vc for vc in guild.voice_channels if len(vc.members) > 0]
                if not canais_com_gente:
                    continue

                canal_escolhido = random.choice(canais_com_gente)
                
                if not os.path.exists(self.audio_folder):
                    print(f"[Erro Invasor] Pasta não encontrada: {self.audio_folder}")
                    continue

                arquivos = [f for f in os.listdir(self.audio_folder) if f.endswith('.mp3')]
                if not arquivos:
                    print(f"[Erro Invasor] Nenhum arquivo .mp3 encontrado em: {self.audio_folder}")
                    continue

                arquivo = random.choice(arquivos)
                audio_path = os.path.join(self.audio_folder, arquivo)
                print(f"Invasor de call ativado: {canal_escolhido.name}, áudio: {arquivo}")

                # Limpa conexões antigas ou presas na marra antes de tentar entrar
                if guild.voice_client:
                    try:
                        await guild.voice_client.disconnect(force=True)
                        await asyncio.sleep(1)
                    except Exception:
                        pass

                vc = None
                try:
                    vc = await canal_escolhido.connect(timeout=15.0, reconnect=False)
                except discord.errors.ClientException as ce:
                    print(f"ClientException ao conectar em {guild.name}: {ce}")
                    continue
                except Exception as e:
                    print(f"Erro ao conectar no canal de {guild.name}: {e}")
                    continue

                try:
                    # Espera estabilização no Mac
                    for _ in range(10):
                        if vc.is_connected():
                            bot_voice = guild.voice_client
                            if bot_voice and bot_voice.is_connected():
                                break
                        await asyncio.sleep(0.5)

                    if not vc.is_connected():
                        print("[Erro Invasor] Status interno de conexão falhou no Mac.")
                        continue

                    if vc.is_playing():
                        vc.stop()
                    
                    audio_source = discord.FFmpegPCMAudio(
                        audio_path, 
                        executable=self.ffmpeg_path, 
                        stderr=True
                    )
                    
                    await asyncio.sleep(1.0)
                    vc.play(audio_source)
                    
                    while vc.is_playing():
                        await asyncio.sleep(0.5)
                        
                except Exception as e:
                    print(f"\n[ERRO] Falha crítica na reprodução do áudio:")
                    print(f"Mensagem: {e}")
                    traceback.print_exc()
                finally:
                    if vc:
                        try:
                            await vc.disconnect(force=True)
                        except Exception:
                            pass
                        # Pequena pausa após desconectar para o Discord processar a saída
                        await asyncio.sleep(1.5)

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
        if self.lock.locked():
            await ctx.send("O invasor já está em ação! Aguarde ele terminar.")
            return
        await ctx.send("Convocando invasor de call!")
        await self.invasor_task()  

async def setup(bot):
    cog = InvasorCall(bot)
    await bot.add_cog(cog)
    if not cog.invasor_task.is_running():
        cog.invasor_task.start()'''