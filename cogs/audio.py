import discord
from discord.ext import commands
import os

class Audio(commands.Cog, name="Áudio"):
    """
    Comandos de áudio do Silvito.
    O bot entra no canal de voz e toca áudios clássicos do SBT, Silvio Santos e memes.
    Use !!help nome_do_comando para saber mais.
    """

    def __init__(self, bot):
        self.bot = bot
        self.ffmpeg_path = "ffmpeg"

    async def play_audio(self, ctx, filename, mensagem_final):
        if ctx.author.voice is None or ctx.author.voice.channel is None:
            await ctx.send("Você precisa estar em um canal de voz pra usar esse comando!")
            return

        voice_channel = ctx.author.voice.channel

        try:
            vc = await voice_channel.connect()
        except discord.errors.ClientException:
            vc = ctx.voice_client

        audio_path = os.path.join('assets', filename)
        if not os.path.isfile(audio_path):
            await ctx.send("Arquivo de áudio não encontrado!")
            return

        vc.stop()
        vc.play(discord.FFmpegPCMAudio(audio_path, executable=self.ffmpeg_path))

        while vc.is_playing():
            await discord.utils.sleep_until(discord.utils.utcnow() + discord.utils.timedelta(seconds=1))

        await vc.disconnect()
        await ctx.send(mensagem_final)

    @commands.command(
        help="Entra na call e toca o áudio do Xaropinho: 'RAPAAAZ!'"
    )
    async def xaropinho(self, ctx):
        """Toca 'RAPAAAZ!' na call do Xaropinho."""
        await self.play_audio(ctx, "rapaz.mp3", "RAPAAAZ! 🎤")

    @commands.command(
        help="Entra na call e toca o áudio 'bobbiegoods'."
    )
    async def bobbiegoods(self, ctx):
        """Toca 'bobbiegoods' na call."""
        await self.play_audio(ctx, "bobbiegoods.mp3", "bobbiegoods tocado! 🎤")

    @commands.command(
        help="Entra na call e toca o áudio 'vtnc'."
    )
    async def vtnc(self, ctx):
        """Toca 'vtnc' na call."""
        await self.play_audio(ctx, "vtnc.mp3", "vtnc tocado! 🎤")

    @commands.command(
        help="Entra na call e toca o áudio 'maoehihi'."
    )
    async def maoe(self, ctx):
        """Toca 'maoehihi' na call."""
        await self.play_audio(ctx, "maoehihi.mp3", "maoehihi tocado! 🎤")
    @commands.command(
        help="Entra na call e toca o áudio 'maoehihi'."
    )
    async def ritmo(self, ctx):
        """Toca 'ritmo de dance' na call."""
        await self.play_audio(ctx, "ritmo.mp3", "ritmo tocado! 🎤")
    @commands.command(
    help="Entra na call e toca o áudio 'É tele é tele é tele senaaaa'."
    )
    async def tele(self, ctx):
        """Toca 'É tele é tele é tele senaaaa' na call."""
        await self.play_audio(ctx, "É tele é tele é tele senaaaa.mp3", "TELE SENAAAA tocado! 🎤")


async def setup(bot):
    await bot.add_cog(Audio(bot))
