from discord.ext import commands
import random
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from toggle_utils import is_func_enabled
import datetime
import asyncio

class Texto(commands.Cog, name="Texto"):
    """
    Comandos de texto, 8ball, lembretes, frases automáticas.
    """

    def __init__(self, bot):
        self.bot = bot
        self.scheduler = AsyncIOScheduler()
        self.canal_id = 704827374893531149  

    @commands.Cog.listener()
    async def on_ready(self):
        print('Cog Texto pronto!')
        if not self.scheduler.running:
            self.scheduler.start()
            # Lembrete automático todo dia 8, às 12h
            self.scheduler.add_job(
                self.enviar_lembrete_spotify,
                'cron',
                day=8,
                hour=12,
                minute=0
            )
        self.bot.loop.create_task(self.silvio_fala_sozinho())

    @commands.command(
        help="Responde 'MAOE' (teste do bot). Use: !!oi"
    )
    async def oi(self, ctx):
        await ctx.send("MAOE")

    @commands.command(
        help="O famoso 8ball do Silvio Santos: responde sim, não ou talvez no estilo SBT. Exemplo: !!ball Vou ganhar na Tele Sena?"
    )
    async def ball(self, ctx, *, pergunta=None):
        respostas = [
            # Sim
            "Com certeza, auditório!", "Sem dúvidas!", "Sim, sim, sim!", "Vai fundo!", "A sorte está do seu lado!",
            "Está escrito nas estrelas do SBT!", "O Silvio aprova!", "Tudo indica que sim!", "A resposta é SIM, auditório!",
            "Claro que vai acontecer!", "Pode apostar nisso!", "O baú da felicidade abriu pra você!", "Só se for agora!",
            "Roque concorda, vai nessa!", "Você nasceu pra isso!", "A porta da esperança está aberta!", "Quem quer dinheiro? Você vai ganhar!", "Absolutamente sim!", "SIMMMMM"
            # Não
            "Não conte com isso…", "Infelizmente não, auditório.", "Melhor não apostar nisso!", "A resposta é não, Silvio!", "Nem o Xaropinho acredita!",
            "As chances são mínimas.", "O baú está trancado pra você hoje!", "Hoje não, mas amanhã quem sabe?", "Melhor desistir agora…", "Sinto dizer, mas não vai rolar.",
            "O Roque não aprovou.", "Silvio fez sinal negativo.", "Isto não estava no script…", "O auditório vai à loucura, mas é não!", "Nãoooooooooo",
            # Talvez/Neutro
            "Pergunte pro Lombardi…", "Responda de novo, auditório…", "Tente novamente, não ouvi direito!", "Só o tempo dirá…", "Depende do auditório...",
            "Vai pela sombra e tenta depois.", "A sorte está indecisa!", "O baú não respondeu.", "As portas podem se abrir ou fechar…", "Consulte o Lombardi depois.",
            "Resposta misteriosa, tente mais tarde.", "Eu não posso revelar agora…", "Pode ser que sim, pode ser que não!", "Fique ligado no próximo programa!",
            "A resposta está no baú… mas tá difícil de abrir.", "O destino é imprevisível, auditório!", "Melhor não responder agora...",
            # Extras e zoeira SBT
            "Xaropinho diz: RAPAZ!", "Nem o Gugu saberia essa!", "É agora ou nunca!", "Tentativa, vai lá!", "Deixe de ser trouxa","Tente a porta da esperança","A sorte está lançada!"
        ]
        if not pergunta:
            await ctx.send("Faça uma pergunta para a 8 ball do Silvio! Ex: `!!ball Vou ganhar na Tele Sena?`")
        else:
            await ctx.send(f"🎱 {random.choice(respostas)}")

    # Lembrete do Spotify, automático
    async def enviar_lembrete_spotify(self):
        canal = self.bot.get_channel(self.canal_id)
        if canal:
            await canal.send("Silvio Santos lembra: Hoje é dia 8! Não esqueça de pagar o Spotify, seus pobres!")
        else:
            print("Canal não encontrado, confira o ID.")

    # Frases aleatórias do Silvio a cada 59 minutos
    frases_aleatorias = [
        "Ma ôeee, vem pra cá, vem pra cá!",
        "Quem quer dinheirooooo?",
        "Ma você veio de onde? De Osasco?",
        "Ma vai pra lá, vai pra lá!",
        "Qual é a música, maestro Zezinho?",
        "Isso é uma vergonha, auditório!",
        "Ma roda a roleta!",
        "Vai, vai, vai, vai, vai!",
        "Olha o aviãozinho do Silvio Santos!",
        "A porta da esperança se abre pra você!",
        "Compre Jequiti!",
        "Ma você tá certo disso, auditório?",
        "E o baú da felicidade abriu pra você!",
        "Ma eu só acredito vendo!",
        "Ma não é possível, auditório!",
        "É dinheiro ou não é dinheiro?",
        "Dá um close nela, câmera cinco!",
        "Eu vou te mandar pro ratinho!",
        "Ha-haeee, ma oeeee!",
        "Vamos pra próxima pergunta, valendo 1 milhão de reais!",
        "Ma quem inventou isso?",
        "Vamos brincar de cabra-cega!",
        "E o bambu?",
        "Você sabe a diferença entre o poste, a mulher e o bambu?"
        "HA HA HA"
        "Roda a Roda"
        "Ganhou 100 reais!"
        # amizade
        "Ô Lua, vem pra cá! Você veio de que planeta, Lua?",
        "Drika, você quer dinheiro ou quer o prêmio surpresa?",
        "Maria, olha o aviãozinho! Pega, Maria!",
        "Lucas, roda a roleta, Lucas! Vai, vai, vai!",
        "Lua, se acertar ganha o baú, se errar ganha uma salva de palmas do auditório!",
        "Drika, você troca o prêmio pelo envelope misterioso?",
        "Maria, tá preparada pra Porta da Esperança?",
        "Lucas, você veio de Osasco, Lucas?",
        "Lua, responde rápido: é dinheiro ou não é dinheiro?",
        "Drika, se errar vai ter que dançar aqui na frente, Drika!",
        "Maria, você é mais esperta que o auditório?",
        "Lucas, roda o pião do baú!",
        "Lua, você trouxe a família toda, Lua?",
        "Drika, já ganhou alguma coisa na vida, Drika?",
        "Maria, olha a pegadinha do malandro! Ma não, é do Silvio mesmo!",
        "Lucas, você acha que é fácil ganhar dinheiro aqui?",
        "Lua, vai querer o prêmio ou vai abrir a caixa surpresa?",
        "Drika, tá nervosa, Drika? Fica calma, Drika!",
        "Maria, quem quer dinheirooooo?",
        "Lucas, o auditório tá torcendo pra você, Lucas!",
        "Lua, acertou, ganhou! Errou, perdeu, Lua!",
        "Drika, ma o que é isso, Drika?",
        "Maria, vem buscar seu prêmio, Maria!",
        "Lucas, não vale colar, hein Lucas?",
        "Lua, olha o aviãozinho! Pega, Lua!",
        "Drika, se ganhar divide com o Silvio, hein?",
        "Maria, dá um sorriso pra câmera cinco!",
        "Lucas, tá certo disso, Lucas?",
        "Lua, roda a roleta que a sorte tá com você!",
        "Drika, você troca o prêmio pelo Lucas?",
        "Maria, esse auditório é só alegria com você, Maria!",
        "Lucas, vai abrir a porta número um ou número dois?",
        "Lua, quem tá com sorte hoje é você, Lua!",
        "Drika, vai levar o prêmio ou vai arriscar tudo?",
        "Maria, olha o Jequiti, Maria!",
        "Lucas, auditório, faz barulho pro Lucas!",
        "Lua, se ganhar chama todo mundo pra pizzaria, Lua!",
        "Drika, tem certeza ou vai pedir ajuda pra plateia?",
        "Maria, olha lá, vai perder pra concorrente, Maria?",
        "Lucas, segura o coração, Lucas!",
        "Lua, auditório gostou da Lua, auditório?",
        "Drika, bota pra rodar, Drika!",
        "Maria, responde: é A, B ou C, Maria?",
        "Lucas, se ganhar pode mandar um abraço pra quem quiser, Lucas!",
        "Lua, vai trocar de lugar com a Drika, Lua?",
        "Drika, tá sentindo pressão do auditório, Drika?",
        "Maria, você acredita na sorte, Maria?",
        "Lucas, faz cara de quem já ganhou, Lucas!",
        # ...adicione mais se quiser
    ]

    async def silvio_fala_sozinho(self):
        await self.bot.wait_until_ready()
        canal = self.bot.get_channel(self.canal_id)
        if not canal:
            print("Canal não encontrado, confira o ID.")
            return
        while not self.bot.is_closed():
            # ------- CHECAGEM DO TOGGLE -------
            guild_id = canal.guild.id  # Pega o id do servidor do canal
            if not is_func_enabled(guild_id, 'texto'):
                await asyncio.sleep(59 * 60)  # Espera e tenta de novo no próximo ciclo
                continue
            # ------- FIM CHECAGEM ------------

            frase = random.choice(self.frases_aleatorias)
            await canal.send(frase)
            await asyncio.sleep(59 * 60)  # 59 minutos
    '''
    async def silvio_fala_sozinho(self):
        await self.bot.wait_until_ready()
        canal = self.bot.get_channel(self.canal_id)
        if not canal:
            print("Canal não encontrado, confira o ID.")
            return
        while not self.bot.is_closed():
            frase = random.choice(self.frases_aleatorias)
            await canal.send(frase)
            await asyncio.sleep(59 * 60)  # 59 minutos'''

async def setup(bot):
    await bot.add_cog(Texto(bot))

