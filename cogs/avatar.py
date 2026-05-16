from discord.ext import commands
from discord import app_commands, Interaction
import discord
import random

FRASES_AVATAR = [
    "Olha só, auditório, que avatar bonito!",
    "Roda a roleta do avatar, produção!",
    "Quem quer avatar novo, auditório?",
    "Ma ôeee, põe o avatar na tela, produção!",
    "Tá com moral, hein! Olha o avatar desse auditório!",
    "Esse avatar é digno do baú da felicidade!",
    "Olha o aviãozinho... quer dizer, o avatar, auditório!",
    "Quem quer dinheiro e avatar bonito?",
    "Silvio Santos aprova esse avatar!",
    "Pega o avatar, Maria!",
    "A porta da esperança abriu para esse avatar!",
]

class Avatar(commands.Cog):
    """Comando para exibir o avatar de um usuário, versão Silvio."""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(
        name="avatar",
        help="Mostra o avatar de um usuário. Use: !!avatar @usuário (ou sem argumento para seu próprio avatar)"
    )
    async def avatar(self, ctx, user: discord.User = None):
        user = user or ctx.author
        frase = random.choice(FRASES_AVATAR)
        await ctx.send(
            f"🖼️ {frase}\n{user.mention}: {user.display_avatar.url}"
        )

    @app_commands.command(
        name="avatar",
        description="Mostra o avatar de um usuário (ou o seu)."
    )
    @app_commands.describe(user="Selecione o usuário (opcional)")
    async def avatar_slash(self, interaction: Interaction, user: discord.User = None):
        user = user or interaction.user
        frase = random.choice(FRASES_AVATAR)
        await interaction.response.send_message(
            f"🖼️ {frase}\n{user.mention}: {user.display_avatar.url}"
        )

async def setup(bot):
    await bot.add_cog(Avatar(bot))
