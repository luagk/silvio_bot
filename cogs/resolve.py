from discord.ext import commands
import random

RESPOSTAS_SILVIO = [
    "Quer resolver? Vem participar do programa, auditório!",
    "Roda a roleta e confia na sorte, auditório!",
    "Chama o Roque pra dar um jeito nisso!",
    "A solução é fácil: joga pro auditório decidir!",
    "Vem pra cá, vem pra cá! O Silvio resolve tudo!",
    "Você troca esse problema por um prêmio surpresa?",
    "Ma ôeeee! Resolve com alegria, auditório!",
    "Se não resolver agora, tenta amanhã no SBT!",
    "Ah, mas isso aí resolve com Jequiti, minha filha!",
    "Problema grande? Só no Show do Milhão!",
    "A porta da esperança se abre pra você!",
    "O auditório já resolveu coisa pior!",
    "Chama o Lombardi pra dar o conselho!",
    "Ah, mas esse problema veio de Osasco?",
    "Vai pra lá, problema! Vai pra lá!",
    "Respondeu certo, ganhou dinheiro! Se errou, ganhou uma salva de palmas!",
    "Você quer que resolva ou prefere trocar pelo envelope misterioso?",
    "Só se for agora, minha filha! Próximo!",
    "Tá com dúvida? Pergunta pro auditório!",
    "Silvio Santos aprova essa solução!",
    "Você já tentou rodar o pião do baú?",
    "Se vira nos trinta pra resolver!",
    "Olha o aviãozinho do Silvio levando os problemas embora!",
    "O problema só não tem solução se não passar no SBT!",
    "Auditório animado resolve qualquer coisa!",
    "Tem que acreditar na sorte, auditório!",
    "Se não der certo, dá risada e tenta de novo!",
    "Aqui no SBT, tudo se resolve com um sorriso!",
    "O patrão resolve, o patrão manda!",
    "Isso aí, só com ajuda da Maísa!",
    "Pode rodar de novo, produção!",
    "Bota na roleta e vê no que dá!",
    "Você acredita mesmo que não tem solução?",
    "Se for fácil, o Silvio resolve! Se for difícil, o Roque tenta!",
    "Ma ôeee, problema vai pra longe daqui!",
    "Com um aviãozinho de dinheiro tudo se resolve!",
    "Vem buscar sua solução no baú da felicidade!",
    "Só acredito vendo, auditório!",
    "Chama a câmera cinco pra filmar a resolução!",
    "Se resolver, dá uma salva de palmas pro auditório!",
    "Quem quer solução levanta a mão, auditório!",
    "Se não tem solução, faz o auditório rir!",
    "Aqui é SBT, não tem problema que dure muito!",
    "Dá um close na solução, câmera cinco!",
    "Prêmio ou solução? Você escolhe!",
    "Roda a roleta: se cair no verde, tá resolvido!",
    "Pode rodar de novo, auditório!",
    "Olha a pegadinha do malandro! Ma não, é do Silvio mesmo!",
    "Resolve ou não resolve? O auditório decide!",
    "Você veio de longe só pra pedir solução? Vai pra lá!",
    "Resolve nada, auditório! Próxima pergunta!",
    "Joga pro Roque e finge que não viu!",
    "Se resolver, eu sorteio um frango assado!",
    "Bota o problema na porta da esperança e reza pra abrir!",
    "Se for difícil, passa pra Maísa. Se for fácil, passa pro ratinho!",
    "Dá uma volta no SBT e depois tenta de novo!",
    "Problema aqui só se resolve com aviãozinho de dinheiro!",
    "Chama a Narcisa, auditório! Ai, que loucura!",
    "Manda pro Gugu resolver no Domingo Legal!",
    "Você quer solução ou quer ver pegadinha?",
    "Resolve com jequiti, resolve com fé, resolve com risada!",
    "Problema teu, auditório! Hahaha ôôô!",
    "Roda a roleta do destino, se cair no vermelho, azar o seu!",
    "Pergunta pro Lombardi, se ele não souber, ninguém sabe!",
    "Só resolve se o auditório bater palma de pé!",
    "Manda pro Datena, que lá sempre resolve... ou não!",
    "Se não resolver, coloca a culpa na produção!",
    "Passa no crediário do baú, depois resolve!",
    "Problema aqui vira prêmio surpresa!",
    "Resolve no SBT ou leva pra Record!",
    "Resolve com barulho de auditório animado!",
    "Bota na conta do patrão!",
    "Joga no show do milhão e vê se sobra troco!",
    "Se o problema for feio, chama o Ratinho!",
    "Só com a risada do Silvio pra resolver isso aí!",
    "Se não resolver, põe um replay e faz de novo!",
    "Se o auditório não ajudar, só na base do sorteio!",
    "Resolve, não resolve, resolve, não resolve… depende do envelope!",
    "Problema de verdade é o salário do Roque!",
    "Faz uma dancinha, que o problema desaparece!",
    "Manda um aviãozinho de solução pro auditório!",
    "Aqui a solução é de graça, mas só vale hoje!",
    "Se não resolver, pelo menos vira meme no WhatsApp!",
    "Aqui só resolve se o auditório gritar ‘Quem quer dinheiro?’",
    "Joga pra plateia e finge que resolveu!",
    "Resolve ou troca por três carnês do baú!",
    "Problema difícil assim só na Tele Sena!",
    "Aqui é auditório raiz, problema Nutella não entra!",
    "Resolve com sorriso aberto e cara de quem já ganhou tudo!",
    "Se não resolver, pelo menos a risada é garantida!",
    "Manda esse problema pra Xuxa, que aqui é Silvio Santos!",
    "Chama a câmera do Gugu, vai que filma a solução!",
    "Problema no SBT? Aqui a gente resolve com papel color set!",
    "Se o Lombardi aparecer, o problema some!",
    "Resolve aí, senão o Chaves vem cobrar depois!",
    "Bota na urna eletrônica e vê o que sai!",
    "Se nada resolver, faz cara de paisagem!",
    "Problema que vem fácil, vai fácil: roda a roleta!",
    "Aqui o único problema é faltar pão de queijo no camarim!",
]


class SilvioResolve(commands.Cog):
    """Silvio resolve qualquer problema do auditório com estilo!"""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(
        help="Silvio resolve seu problema com uma solução e frase clássica. Use: !!resolve <seu problema>"
    )
    async def resolve(self, ctx, *, problema: str = None):
        if not problema:
            await ctx.send("Conta o seu problema, auditório! Exemplo: !!resolve Não consigo ganhar no baú.")
            return
        resposta = random.choice(RESPOSTAS_SILVIO)
        await ctx.send(
            f"🧙‍♂️ Você disse: **{problema}**\n"
            f"Silvio responde: {resposta}"
        )

async def setup(bot):
    await bot.add_cog(SilvioResolve(bot))
