import os
import random
import asyncio
import glob
import difflib
from typing import List, Optional

import discord
from discord import app_commands
from discord.ext import commands
import traceback  # ADICIONADO AQUI

AUDIO_EXTS = (".mp3", ".wav", ".flac", ".m4a", ".ogg")
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SETS_ROOT = os.path.join(BASE_DIR, "assets", "sets")
FFMPEG_OPTS = {
    "before_options": "-nostdin",
    "options": "-vn"
}

def _guess_ffmpeg_path() -> str:
    env = os.getenv("SILVIO_FFMPEG")
    if env and os.path.exists(env):
        return env

    # Caminho comum no Windows
    common_windows = r"C:\lgomes\ffmpeg-7.1.1-essentials_build\bin\ffmpeg.exe"
    if os.name == "nt":  # Windows
        if os.path.exists(common_windows):
            return common_windows
        return "ffmpeg"  # fallback para PATH

    # Para Mac/Linux, apenas assume que 'ffmpeg' está no PATH
    return "ffmpeg"

FFMPEG_EXEC = _guess_ffmpeg_path()
SILVIO_PREFIX = "💼👔 Silvio Santos:"

def _list_set_files() -> List[str]:
    if not os.path.isdir(SETS_ROOT):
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
        if ctx.author is None or not isinstance(ctx.author, (discord.Member,)):
            raise commands.CommandError("Autor inválido.")
        if ctx.author.voice is None or ctx.author.voice.channel is None:
            raise commands.CommandError("Ôô, meu filho! Entre em um canal de voz primeiro, por gentileza!")

        vc: discord.VoiceClient = ctx.guild.voice_client if ctx.guild else None
        if vc and vc.is_connected():
            if ctx.author.voice.channel != vc.channel:
                await vc.move_to(ctx.author.voice.channel)
            return vc
        return await ctx.author.voice.channel.connect()

    def _play_source(self, path: str) -> discord.AudioSource:
        return discord.FFmpegPCMAudio(executable=FFMPEG_EXEC, source=path, **FFMPEG_OPTS)

    async def _start_play(self, ctx: commands.Context, path: str):
        if not os.path.isfile(path):
            raise commands.CommandError("Arquivo não encontrado.")
        vc = await self._ensure_voice(ctx)
        if vc.is_playing() or vc.is_paused():
            vc.stop()
        source = self._play_source(path)
        vc.play(source)

    @dj_group.command(name="help", description="Ajuda dos comandos de DJ.")
    async def help(self, ctx: commands.Context):
        sets = _list_set_files()
        example = _display_name(sets[0]) if sets else "meu-set-exemplo"
        embed = discord.Embed(
            title="🎧 Programa Musical do Patrão!",
            description=(
                f"{SILVIO_PREFIX} Alô produção! Vamos tocar os seus sets com aquele capricho!\n\n"
                "**Como usar:**\n"
                f"• `!!dj entrar` — Eu entro na sua call, mas só se autorizar, hein!\n"
                f"• `!!dj aleatorio` — Eu toco um set *qualquer* da pasta. Quem quer dinheiro?\n"
                f"• `!!dj tocar <parte do nome>` — Não precisa o nome certinho, eu entendo! Ex.: `!!dj tocar {example}`\n"
                f"• `!!dj lista` — Mostro os sets disponíveis (nomes amigáveis).\n"
                f"• `!!dj pausar` / `!!dj continuar` / `!!dj parar` — Controle total!\n"
                f"• `!!dj sair` — Eu saio da call, mas volto quando chamar!\n\n"
                "**Slash também funciona!** Use `/dj ...` com os mesmos subcomandos.\n\n"
                f"**FFmpeg:** estou usando: `{FFMPEG_EXEC}` (ajuste com env `SILVIO_FFMPEG` se quiser)."
            ),
            color=discord.Color.gold()
        )
        await ctx.reply(embed=embed, mention_author=False)

    @dj_group.command(name="entrar", description="Entra no canal de voz do usuário.")
    async def entrar(self, ctx: commands.Context):
        try:
            await self._ensure_voice(ctx)
            await ctx.reply(f"{SILVIO_PREFIX} Eu já estou prontinho no seu canal! Quem quer ouvir música, levanta a mão! ✋", mention_author=False)
        except commands.CommandError as e:
            await ctx.reply(f"{SILVIO_PREFIX} {e}", mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Deu um xablau aqui: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

    @dj_group.command(name="sair", description="Sai do canal de voz.")
    async def sair(self, ctx: commands.Context):
        try:
            vc: discord.VoiceClient = ctx.guild.voice_client if ctx.guild else None
            if vc and vc.is_connected():
                await vc.disconnect()
                await ctx.reply(f"{SILVIO_PREFIX} Eu vou ali e já volto, hein! 👋", mention_author=False)
            else:
                await ctx.reply(f"{SILVIO_PREFIX} Eu nem entrei na call ainda, minha filha!", mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Deu um xablau aqui: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

    @dj_group.command(name="lista", description="Lista os sets disponíveis.")
    async def lista(self, ctx: commands.Context):
        try:
            files = _list_set_files()
            if not files:
                await ctx.reply(f"{SILVIO_PREFIX} Não achei nenhum set em `assets/sets`. Coloca lá pra eu brilhar!", mention_author=False)
                return
            names = [f"• {_display_name(p)}" for p in sorted(files, key=_display_name)]
            chunk = []
            total = 0
            header = f"{SILVIO_PREFIX} Olha os sets do patrão:\n"
            limit = 1900
            for line in names:
                if total + len(line) + (0 if total else len(header)) > limit:
                    await ctx.reply(header + "\n".join(chunk), mention_author=False)
                    chunk, total = [], 0
                chunk.append(line)
                total += len(line) + 1
            if chunk:
                await ctx.reply(header + "\n".join(chunk), mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Deu um xablau aqui: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

    @dj_group.command(name="tocar", description="Toca um set pelo nome (aceita parte do nome).")
    @app_commands.describe(nome="Parte do nome do set (sem precisar exato)")
    async def tocar(self, ctx: commands.Context, *, nome: str):
        try:
            files = _list_set_files()
            if not files:
                await ctx.reply(f"{SILVIO_PREFIX} Cadê os sets? Coloque seus áudios em `assets/sets` pra eu trabalhar!", mention_author=False)
                return

            path = _search_by_partial(nome, files)
            if not path:
                await ctx.reply(f"{SILVIO_PREFIX} Não encontrei nada parecido com **{nome}**. Tenta outra parte do nome, vamos ver!", mention_author=False)
                return

            await self._start_play(ctx, path)
            await ctx.reply(f"{SILVIO_PREFIX} E atenção, Brasil! Tocando **{_display_name(path)}** agora mesmo! 🎶", mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Deu um xablau aqui: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

    @tocar.autocomplete("nome")
    async def tocar_autocomplete(self, interaction: discord.Interaction, current: str):
        files = _list_set_files()
        names = [_display_name(p) for p in files]
        current_lower = current.lower()
        candidates = [n for n in names if current_lower in n.lower()] or names
        candidates = sorted(candidates, key=lambda n: len(n))[:25]
        return [app_commands.Choice(name=n, value=n) for n in candidates]

    @dj_group.command(name="aleatorio", description="Entra na call e toca um set aleatório.")
    async def aleatorio(self, ctx: commands.Context):
        try:
            files = _list_set_files()
            if not files:
                await ctx.reply(f"{SILVIO_PREFIX} Ainda não tem música no baú! Coloque seus sets em `assets/sets`.", mention_author=False)
                return
            path = random.choice(files)
            await self._start_play(ctx, path)
            await ctx.reply(f"{SILVIO_PREFIX} Quem quer surpresa? Tocando agora **{_display_name(path)}**!", mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Rapaz, parece que deu ruim: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

    @dj_group.command(name="ffmpeg", description="Mostra qual executável do FFmpeg estou usando.")
    async def ffmpeg_cmd(self, ctx: commands.Context):
        await ctx.reply(f"{SILVIO_PREFIX} Eu vou com este aqui: `{FFMPEG_EXEC}`. Se quiser mudar, defina a env `SILVIO_FFMPEG`.", mention_author=False)

    @dj_group.command(name="pausar", description="Pausa a reprodução atual.")
    async def pausar(self, ctx: commands.Context):
        try:
            vc: discord.VoiceClient = ctx.guild.voice_client if ctx.guild else None
            if vc and vc.is_playing():
                vc.pause()
                await ctx.reply(f"{SILVIO_PREFIX} Pausado! Respira, respira...", mention_author=False)
            else:
                await ctx.reply(f"{SILVIO_PREFIX} Não tem nada tocando, meu amor!", mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Deu um xablau aqui: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

    @dj_group.command(name="continuar", description="Continua a reprodução pausada.")
    async def continuar(self, ctx: commands.Context):
        try:
            vc: discord.VoiceClient = ctx.guild.voice_client if ctx.guild else None
            if vc and vc.is_paused():
                vc.resume()
                await ctx.reply(f"{SILVIO_PREFIX} Voltamos com a nossa programação normal!", mention_author=False)
            else:
                await ctx.reply(f"{SILVIO_PREFIX} Não há nada pausado, minha filha!", mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Deu um xablau aqui: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

    @dj_group.command(name="parar", description="Para a reprodução atual.")
    async def parar(self, ctx: commands.Context):
        try:
            vc: discord.VoiceClient = ctx.guild.voice_client if ctx.guild else None
            if vc and (vc.is_playing() or vc.is_paused()):
                vc.stop()
                await ctx.reply(f"{SILVIO_PREFIX} Parou, parou, parou!", mention_author=False)
            else:
                await ctx.reply(f"{SILVIO_PREFIX} Não estou tocando nada agora, ué!", mention_author=False)
        except Exception as e:
            tb = traceback.format_exc()
            await ctx.reply(f"{SILVIO_PREFIX} Deu um xablau aqui: {e}\n```{tb[:500]}```", mention_author=False)
            print(tb)

async def setup(bot: commands.Bot):
    await bot.add_cog(DjSet(bot))
