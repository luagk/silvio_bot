from discord.ext import commands
import random
import asyncio
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ARQUIVO_MUSICAS = os.path.join(BASE_DIR, "assets", "qual_musica", "musicas.txt")

def carregar_perguntas():
    perguntas = []
    if not os.path.exists(ARQUIVO_MUSICAS):
        return perguntas
    with open(ARQUIVO_MUSICAS, "r", encoding="utf-8") as f:
        linhas = [l.strip() for l in f if l.strip()]
        for i in range(0, len(linhas), 2):
            dica = linhas[i]
            respostas = [r.strip().lower() for r in linhas[i+1].split(",")]
            perguntas.append({"dica": dica, "resposta": respostas})
    return perguntas

class QualEMusica(commands.Cog):
    """Jogo Qual é a Música? com rounds e placar."""

    def __init__(self, bot):
        self.bot = bot
        self.em_jogo = False

    @commands.command(
        name="musica",
        help="Jogo de rounds: !!musica <quantidade de rounds> (ex: !!musica 5)"
    )
    async def musica(self, ctx, rounds: int = 3):
        if self.em_jogo:
            await ctx.send("Já tem uma sessão de música rolando! Aguarde terminar.")
            return
        perguntas = carregar_perguntas()
        if not perguntas:
            await ctx.send("Não há perguntas em assets/musicas.txt, auditório!")
            return
        if rounds < 1:
            await ctx.send("Coloque pelo menos 1 round, auditório!")
            return

        self.em_jogo = True
        placar = {}
        rodadas = 0
        perguntas_rodada = random.sample(perguntas, min(rounds, len(perguntas)))
        await ctx.send(f"🎤 **Qual é a Música** começando com **{len(perguntas_rodada)} rounds**!\nPrimeiro a acertar cada rodada ganha ponto. Responda no chat!")

        for pergunta in perguntas_rodada:
            rodadas += 1
            dica = pergunta["dica"]
            respostas = pergunta["resposta"]
            await ctx.send(f"🎶 **Round {rodadas}**\nDica: {dica}")

            def check(m):
                return (
                    m.channel == ctx.channel and
                    not m.author.bot and
                    m.content.lower().strip() in respostas
                )

            try:
                resposta = await self.bot.wait_for("message", check=check, timeout=30)
                user = resposta.author
                placar[user] = placar.get(user, 0) + 1
                await ctx.send(f"👏 Parabéns, {user.mention}! Você acertou o round! Quem quer dinheiro?")
            except asyncio.TimeoutError:
                await ctx.send("⏱️ Ninguém acertou! A resposta era: " + respostas[0].title())

            await asyncio.sleep(2)  # Pausa curta entre rounds

        # Mostra placar final
        if placar:
            ranking = sorted(placar.items(), key=lambda x: x[1], reverse=True)
            texto = "**🏆 Placar Final:**\n"
            for pos, (user, pontos) in enumerate(ranking, 1):
                texto += f"{pos}º {user.mention}: {pontos} ponto(s)\n"
            await ctx.send(texto)
        else:
            await ctx.send("Ninguém marcou ponto no auditório dessa vez, Silvio ficou triste! 😭")

        self.em_jogo = False

async def setup(bot):
    await bot.add_cog(QualEMusica(bot))
