import os
import random
import asyncio
import glob
import difflib
from typing import List, Optional
import traceback

import discord
from discord import app_commands
from discord.ext import commands

# Configurações de áudio
AUDIO_EXTS = (".mp3", ".wav", ".flac", ".m4a", ".ogg")

# Caminho da cog
COG_DIR = os.path.dirname(__file__)
SETS_ROOT = os.path.normpath(os.path.join(COG_DIR, "..", "assets", "sets"))

FFMPEG_OPTS = {
    "before_options": "-nostdin",
    "options": "-vn"
}

def _guess_ffmpeg_path() -> str:
    env = os.getenv("SILVIO_FFMPEG")
    if env and os.path.exists(env):
        return env

    common_windows = r"C:\lgomes\ffmpeg-7.1.1-essentials_build\bin\ffmpeg.exe"
    if os.name == "nt":  # Windows
        if os.path.exists(common_windows):
            return common_windows
        return "ffmpeg"

    # Mac/Linux
    return "ffmpeg"

FFMPEG_EXEC = _guess_ffmpeg_path()
SILVIO_PREFIX = "💼👔 Silvio Santos:"

def _list_set_files() -> List[str]:
    if not os.path.isdir(SETS_ROOT):
        print(f"[DEBUG] Não encontrei a pasta de sets: {SETS_ROOT}")
        return []
    files = []
    for ext in AUDIO_EXTS:
        files.extend(glob.glob(os.path.join(SETS_ROOT, f"**/*{ext}"), recursive=True))
    return [os.path.normpath(f) for f in files]

def _display_name(path: str) -> str:
    rel = os.path.relpath(path, SETS_ROOT)
    base, _ = os.path.splitext(rel)
    return base.replace(os.sep, "/")

def _search_by_partial(query: str, pool: List[str]) -> Optional[str]:
    if not query:
        return None
    q = query.lower()
    substr_hits = [p for p in pool if q in _display_name(p).lower()]
    if substr_hits:
        substr_hits.sort(key=lambda p: len(_display_name(p)))
        return substr_hits[0]
    names = [_display_name(p) for p in pool]
    matches = difflib.get_close_matches(query, names, n=1, cutoff=0.55)
    if matches:
        target_name = matches[0]
        for p in pool:
            if _display_name(p) == target_name:
                return p
    return None

class DjSet(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.hybrid_group(name="dj", with_app_command=True, invoke_without_command=True)
    async def dj_group(self, ctx: commands.Context):
        if ctx.invoked_subcommand is None:
            await self.help(ctx)

    async def _ensure_voice(self, ctx: commands.Context):
        if ctx.author is None or not isinstance(ctx.author, discord.Member):
            raise commands.CommandError("Autor inválido.")
        if ctx.author.voice is None or ctx.author.voice.channel is None:
            raise commands.CommandError("Entre em um canal de voz primeiro!")

        vc: discord.VoiceClient = ctx.guild.voice_client
        if vc is None or not vc.is_connected():
            vc = await ctx.author.voice.channel.connect()
        elif vc.channel != ctx.author.voice.channel:
            await vc.move_to(ctx.author.voice.channel)
        return vc

    def _play_source(self, path: str) -> discord.AudioSource:
        return discord.FFmpegPCMAudio(executable=FFMPEG_EXEC, source=path, **FFMPEG_OPTS)

    async def _start_play(self, ctx: commands.Context, path: str):
        if not os.path.isfile(path):
            raise commands.CommandError("Arquivo não encontrado.")
        vc = await self._ensure_voice(ctx)
        if vc.is_playing() or vc.is_paused():
            vc.stop()

        def after_playing(error):
            if error:
                print(f"Erro no FFmpeg: {error}")
            # Se quiser desconectar automaticamente, pode usar:
            # coro = vc.disconnect()
            # fut = asyncio.run_coroutine_threadsafe(coro, self.bot.loop)
            # try: fut.result()
            # except: pass

        vc.play(self._play_source(path), after=after_playing)

    @dj_group.command(name="help", description="Ajuda dos comandos de DJ.")
    async def help(self, ctx: commands.Context):
        sets = _list_set_files()
        example = _display_name(sets[0]) if sets else "meu-set-exemplo"
        embed = discord.Embed(
            title="🎧 Programa Musical do Patrão!",
            description=(
                f"{SILVIO_PREFIX} Alô produção! Vamos tocar os seus sets com aquele capricho!\n\n"
                "**Como usar:**\n"
                f"• `!!dj entrar`\n"
                f"• `!!dj aleatorio`\n"
                f"• `!!dj tocar <parte do nome>` Ex.: `!!dj tocar {example}`\n"
                f"• `!!dj lista`\n"
                f"• `!!dj pausar` / `!!dj continuar` / `!!dj parar`\n"
                f"• `!!dj sair`\n\n"
                "**Slash também funciona!** Use `/dj ...`.\n"
                f"**FFmpeg:** `{FFMPEG_EXEC}`"
            ),
            color=discord.Color.gold()
        )
        await ctx.reply(embed=embed, mention_author=False)

    # Entrar no canal
    @dj_group.command(name="entrar")
    async def entrar(self, ctx: commands.Context):
        try:
            await self._ensure_voice(ctx)
            await ctx.reply(f"{SILVIO_PREFIX} Estou no canal! ✋", mention_author=False)
        except commands.CommandError as e:
            await ctx.reply(f"{SILVIO_PREFIX} {e}", mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Erro: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

    # Sair do canal
    @dj_group.command(name="sair")
    async def sair(self, ctx: commands.Context):
        try:
            vc: discord.VoiceClient = ctx.guild.voice_client
            if vc and vc.is_connected():
                await vc.disconnect()
                await ctx.reply(f"{SILVIO_PREFIX} Saí da call! 👋", mention_author=False)
            else:
                await ctx.reply(f"{SILVIO_PREFIX} Nem entrei ainda!", mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Erro: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

    # Lista sets
    @dj_group.command(name="lista")
    async def lista(self, ctx: commands.Context):
        files = _list_set_files()
        if not files:
            await ctx.reply(f"{SILVIO_PREFIX} Nenhum set encontrado em `assets/sets`.", mention_author=False)
            return
        names = [f"• {_display_name(p)}" for p in sorted(files, key=_display_name)]
        chunk, total = [], 0
        header = f"{SILVIO_PREFIX} Sets disponíveis:\n"
        limit = 1900
        for line in names:
            if total + len(line) + (0 if total == 0 else len(header)) > limit:
                await ctx.reply(header + "\n".join(chunk), mention_author=False)
                chunk, total = [], 0
            chunk.append(line)
            total += len(line) + 1
        if chunk:
            await ctx.reply(header + "\n".join(chunk), mention_author=False)

    # Tocar set pelo nome
    @dj_group.command(name="tocar")
    @app_commands.describe(nome="Parte do nome do set")
    async def tocar(self, ctx: commands.Context, *, nome: str):
        files = _list_set_files()
        if not files:
            await ctx.reply(f"{SILVIO_PREFIX} Nenhum set encontrado!", mention_author=False)
            return
        path = _search_by_partial(nome, files)
        if not path:
            await ctx.reply(f"{SILVIO_PREFIX} Nenhum set parecido com **{nome}**.", mention_author=False)
            return
        await self._start_play(ctx, path)
        await ctx.reply(f"{SILVIO_PREFIX} Tocando **{_display_name(path)}**!", mention_author=False)

    # Tocar set aleatório
    @dj_group.command(name="aleatorio")
    async def aleatorio(self, ctx: commands.Context):
        files = _list_set_files()
        if not files:
            await ctx.reply(f"{SILVIO_PREFIX} Nenhum set encontrado!", mention_author=False)
            return
        path = random.choice(files)
        await self._start_play(ctx, path)
        await ctx.reply(f"{SILVIO_PREFIX} Tocando aleatório: **{_display_name(path)}**!", mention_author=False)

    # Comandos de controle
    @dj_group.command(name="pausar")
    async def pausar(self, ctx: commands.Context):
        vc: discord.VoiceClient = ctx.guild.voice_client
        if vc and vc.is_playing():
            vc.pause()
            await ctx.reply(f"{SILVIO_PREFIX} Pausado!", mention_author=False)
        else:
            await ctx.reply(f"{SILVIO_PREFIX} Nada tocando para pausar.", mention_author=False)

    @dj_group.command(name="continuar")
    async def continuar(self, ctx: commands.Context):
        vc: discord.VoiceClient = ctx.guild.voice_client
        if vc and vc.is_paused():
            vc.resume()
            await ctx.reply(f"{SILVIO_PREFIX} Continuando!", mention_author=False)
        else:
            await ctx.reply(f"{SILVIO_PREFIX} Nada pausado para continuar.", mention_author=False)

    @dj_group.command(name="parar")
    async def parar(self, ctx: commands.Context):
        vc: discord.VoiceClient = ctx.guild.voice_client
        if vc and (vc.is_playing() or vc.is_paused()):
            vc.stop()
            await ctx.reply(f"{SILVIO_PREFIX} Parou!", mention_author=False)
        else:
            await ctx.reply(f"{SILVIO_PREFIX} Nada tocando para parar.", mention_author=False)

    @dj_group.command(name="ffmpeg")
    async def ffmpeg_cmd(self, ctx: commands.Context):
        await ctx.reply(f"{SILVIO_PREFIX} FFmpeg usado: `{FFMPEG_EXEC}`", mention_author=False)

async def setup(bot: commands.Bot):
    await bot.add_cog(DjSet(bot))