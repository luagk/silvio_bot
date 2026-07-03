from discord.ext import commands
import random
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FRASES_PATH  = os.path.join(BASE_DIR, "assets", "casos_familia", "casos_frases.txt")

def carregar_frases():
    if not os.path.exists(FRASES_PATH):
        return ["Hoje no Casos de Família: {user1} e {user2} vão resolver tudo no auditório!"]
    with open(FRASES_PATH, "r", encoding="utf-8") as f:
        linhas = [l.strip() for l in f if l.strip()]
    return linhas or ["Hoje no Casos de Família: {user1} e {user2} vão resolver tudo no auditório!"]

class CasosDeFamilia(commands.Cog):
    """Comando Casos de Família estilo auditório."""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(
        name="casosdefamilia",
        help="Gera uma manchete de Casos de Família para dois mencionados. Use: !!casosdefamilia @user1 @user2"
    )
    async def casosdefamilia(self, ctx, user1: commands.MemberConverter = None, user2: commands.MemberConverter = None):
        if not user1 or not user2:
            await ctx.send("Você precisa mencionar DUAS pessoas! Exemplo: !!casosdefamilia @Maria @Lucas")
            return
        frases = carregar_frases()
        frase = random.choice(frases)
        anuncio = "📺 VOCÊ ESTÁ ASSISTINDO... **CASOS DE FAMÍLIA**! VAMOS DIRETO PARA O DRAMA:\n"
        mensagem = anuncio + frase.format(user1=user1.mention, user2=user2.mention)
        await ctx.send(mensagem)

async def setup(bot):
    await bot.add_cog(CasosDeFamilia(bot))
