from discord.ext import commands
from discord import app_commands, Interaction
import discord
import random
import os
import json
import datetime

BICHINHO_PATH = "assets/pets/bichinhos.json"
PETS_PATH = "assets/pets"
EVENTOS_PATH = "assets/eventos.txt"
INTERACOES_PATH = "assets/pets/visitas/interacoes_visita.json"
VISITAS_PATH = "assets/pets/visitas"

MASCOTES = [
    {"id": "gaviaobaudobau", "nome": "Gavião do Baú", "img": "gaviaobaudobau.png", "personalidade": "Ladrão safado, mestre dos golpes do baú. Se vacilar, ele leva até seu XP."},
    {"id": "patricia", "nome": "Patrícia", "img": "patricia.png", "personalidade": "Evangelica, família, bons costumes e carismática. Ama os pobres e sempre dá sermão no grupo da família."},
    {"id": "maisa", "nome": "Maísa", "img": "maisa.gif", "personalidade": "Prima de todo mundo, rainha da zoeira e pronta pra causar exposed."},
    {"id": "playstation", "nome": "Playstation", "img": "playstation.gif", "personalidade": "Filho do Yudi, só sabe falar 'playstation! playstation!'. É tipo um Pokémon raro, mas só tem um ataque."},
    {"id": "peruca", "nome": "Peruca", "img": "peruca.gif", "personalidade": "A Peruca do Silvio Santos que criou vida e agora quer apresentar o próprio programa."},
    {"id": "hatsunemiku", "nome": "Hatsune Miku", "img": "hatsunemiku.jpg", "personalidade": "Vocaloid fissurada em Tele Sena, maior compradora de carnês do universo otaku."},
    {"id": "telecururu", "nome": "Telecururu", "img": "telecururu.gif", "personalidade": "O maior fofoqueiro de todos os tempos. Sabe de todos os babados do SBT."},
    {"id": "lombrigatelesena", "nome": "Lombriga da Tele Sena", "img": "lombrigatelesena.gif", "personalidade": "Uma lombriguinha que se deu bem na vida e conseguiu um bom emprego. Agora só quer saber de status."},
    {"id": "teleseninha", "nome": "Teleseninha", "img": "teleseninha.gif", "personalidade": "Cartela de Tele Sena com vida própria, simpático, gente boa e aquele amigo que sempre te dá azar."},
    {"id": "roque", "nome": "Roque", "img": "roque.jpg", "personalidade": "O próprio Roque: resenha pura, mestre dos sorteios e animador oficial do rolê."},
    {"id": "lombardi", "nome": "Lombardi", "img": "lombardi.jpg", "personalidade": "O próprio Lombardi: voz misteriosa, só aparece pra soltar uma piada, some do nada."},
    {"id": "xaropinho", "nome": "Xaropinho", "img": "xaropinho.gif", "personalidade": "O próprio Xaropinho: zoeiro, faz piada com tudo, rei do 'RAPAZ'."},
    {"id": "invasordacall", "nome": "Invasor da Call", "img": "invasordacall.gif", "personalidade": "1000% zoeira, mestre do huehue br, invade call sem avisar e faz pegadinha. É o maior inimigo do Lucas."},
    {"id": "silviosalles", "nome": "Silvio Salles", "img": "silviosalles.jpg", "personalidade": "Silvio Santos da Shopee, versão genérica do Pânico, só fala bobagem."},
    {"id": "liminha", "nome": "Liminha", "img": "liminha.jpg", "personalidade": "O próprio Liminha: braço direito do Silvio, sempre pronto pra animação e confusão."},
    {"id": "gugu", "nome": "Gugu", "img": "gugu.gif", "personalidade": "O próprio Gugu: adora auditório, prêmios e mandar o 'valendo!'. Eterna alegria."},
    {"id": "josoares", "nome": "Jô Soares", "img": "josoares.gif", "personalidade": "O próprio Jô: papo cabeça e zoeira fina, sempre com um sanduíche na mão."},
    {"id": "danilogentili", "nome": "Danilo Gentili", "img": "danilogentili.png", "personalidade": "O próprio: zoeiro, sem limites e pronto pra tirar sarro de tudo e todos."},
    {"id": "ratinho", "nome": "Ratinho", "img": "ratinho.gif", "personalidade": "O próprio: barraco, polêmica e pronto pra fazer DNA ao vivo se deixar."},
    {"id": "raulgil", "nome": "Raul Gil", "img": "raulgil.gif", "personalidade": "O próprio: todo mundo vai cantar, só não vale desafinar! Especialista em chapéu."},
    {"id": "markito", "nome": "Markito", "img": "markito.gif", "personalidade": "O próprio: muito feio, zoado até pela família, mas nunca falta no SBT."},
    {"id": "bozo", "nome": "Bozo", "img": "bozo.gif", "personalidade": "Palhaço perturbado, mulherengo, viciado em confusão e dono do riso mais sinistro do SBT."},
    {"id": "silvia", "nome": "Silvia", "img": "silvia.jpeg", "personalidade": "Filha chata do patrão, pior chefe do mundo. Vive dizendo 'meu pai é o dono disso aqui'."},
    {"id": "hebecamargo", "nome": "Hebe Camargo", "img": "hebe.gif", "personalidade": "Fofa, querida, a boazinha do SBT. Todo mundo quer dar um selinho nela."},
    {"id": "eliana", "nome": "Eliana", "img": "eliana.gif", "personalidade": "Fada sensata das tardes, rainha dos dedinhos e amiga dos extraterrestres."},
    {"id": "chaves", "nome": "Chaves", "img": "chaves.gif", "personalidade": "O próprio: puro suco da infância, sempre com fome e metendo o louco na vila."},
    {"id": "kiko", "nome": "Kiko", "img": "kiko.gif", "personalidade": "O próprio: manhoso, chorão, mas dono das melhores bolinhas do bairro."},
    {"id": "seumadruga", "nome": "Seu Madruga", "img": "seumadruga.gif", "personalidade": "O próprio: mestre da malandragem, caloteiro profissional e filósofo do aluguel atrasado."},
    {"id": "chapolin", "nome": "Chapolin Colorado", "img": "chapolin.gif", "personalidade": "O próprio: herói mais atrapalhado da TV, sempre salva todo mundo (sem querer querendo)."},
    {"id": "seumadroga", "nome": "Seu Madroga", "img": "seumadroga.png", "personalidade": "Primo do Seu Madruga, só pensa em 'brisadeiro' e não recusa uma zoeira."},
    {"id": "baconsena", "nome": "Bacon Sena", "img": "baconsena.jpg", "personalidade": "Porquinho da Tele Sena, sonho de todo churrasqueiro e melhor amigo da Lombriga."},
]

ATRIBUTOS = ["fome", "felicidade", "energia"]
MAX = 100
MIN = 0
DECAY_HORA = {"fome": 6, "felicidade": 4, "energia": 7}

# --- NOVAS ATIVIDADES E ALIMENTOS ---
ATIVIDADES = {
    # --------- COMIDAS BOAS ---------
    "pao_de_queijo": {
        "nome": "Pão de Queijo", "fome": +40, "felicidade": +15, "energia": 0,
        "txt": "comeu pão de queijo e ficou satisfeito!"
    },
    "coxinha": {
        "nome": "Coxinha de Auditório", "fome": +30, "felicidade": +20, "energia": 0,
        "txt": "mandou ver numa coxinha igual do SBT!"
    },
    "yakissoba": {
        "nome": "Yakissoba", "fome": +32, "felicidade": +8, "energia": +7,
        "txt": "experimentou yakissoba de feira e aprovou!"
    },
    "nhoque": {
        "nome": "Nhoque da Sorte", "fome": +35, "felicidade": +12, "energia": +3,
        "txt": "comeu nhoque da sorte e pediu dinheiro pro Silvio!"
    },
    "misto_quente": {
        "nome": "Misto Quente", "fome": +25, "felicidade": +5, "energia": +5,
        "txt": "devorou um misto quente esperto!"
    },
    "brigadeiro": {
        "nome": "Brigadeiro", "fome": +10, "felicidade": +30, "energia": 0,
        "txt": "comeu brigadeiro e ficou hiperativo!"
    },
    "melancia": {
        "nome": "Melancia", "fome": +15, "felicidade": +10, "energia": +10,
        "txt": "saboreou uma melancia do Silvio!"
    },
    "feijoada": {
        "nome": "Feijoada Completa", "fome": +80, "felicidade": +20, "energia": -40,
        "txt": "encheu o bucho na feijoada e agora só quer tirar uma soneca!"
    },
    "miojo": {
        "nome": "Miojo", "fome": +20, "felicidade": +8, "energia": -3,
        "txt": "mandou um miojão em 3 minutos e resolveu a fome!"
    },
    # --------- COMIDAS ZUADAS / NEGATIVAS ---------
    "morango_do_amor": {
        "nome": "Morango do Amor Intoxicado", "fome": -12, "felicidade": -8, "energia": -15,
        "txt": "comeu morango do amor da praça e ficou intoxicado! Vai faltar ao programa hoje..."
    },
    "chuchu": {
        "nome": "Chuchu", "fome": +4, "felicidade": -15, "energia": -5,
        "txt": "comeu chuchu sem tempero e ficou desanimado..."
    },
    "cebola_crua": {
        "nome": "Cebola Crua", "fome": +2, "felicidade": -10, "energia": -8,
        "txt": "experimentou cebola crua, chorou e ninguém entendeu nada!"
    },
    "figado": {
        "nome": "Fígado acebolado", "fome": +15, "felicidade": -12, "energia": -10,
        "txt": "comeu fígado acebolado e se arrependeu amargamente!"
    },
    "abobora": {
        "nome": "Abóbora", "fome": +6, "felicidade": -4, "energia": -4,
        "txt": "comeu abóbora e fez careta, mas pelo menos não ficou com fome..."
    },
    # --------- AMIGOS E DIVERSÃO ---------
    "rolê_drie": {
        "nome": "Rolê com a Drie", "fome": -10, "felicidade": +40, "energia": -10,
        "txt": "saiu pra dar um rolê com a Drie e voltou só risada!"
    },
    "gamer_lucas": {
        "nome": "Sessão Gamer com Lucas", "fome": -15, "felicidade": +25, "energia": -20,
        "txt": "jogou videogame com o Lucas, perdeu todas, mas deu muita risada!"
    },
    "papoterapia_luana": {
        "nome": "Papoterapia com Luana", "fome": 0, "felicidade": +35, "energia": +10,
        "txt": "desabafou e recebeu conselhos filosóficos da Luana. Tá pronto pra próxima rodada!"
    },
    "fofoca_maria": {
        "nome": "Fofoca com Maria", "fome": 0, "felicidade": +30, "energia": 0,
        "txt": "ficou sabendo de todas as fofocas novas com a Maria e gargalhou muito!"
    },
    # --------- MAIS ATIVIDADES LENDÁRIAS ---------
    "baudelucas": {
        "nome": "Baú do Lucas", "fome": +100, "felicidade": 0, "energia": 0,
        "txt": "achou o Baú do Lucas e ficou empanturrado! Fome 100%!"
    },
    "abraço_drie": {
        "nome": "Abraço da Drie", "fome": 0, "felicidade": +100, "energia": 0,
        "txt": "ganhou aquele abraço da Drie e a felicidade explodiu! 100%!"
    },
    "cafezão_luana": {
        "nome": "Cafezão da Luana", "fome": 0, "felicidade": 0, "energia": +100,
        "txt": "tomou um cafezão feito pela Luana e agora tá 100% elétrico!"
    },
    "show_maria": {
        "nome": "Show da Maria", "fome": +20, "felicidade": +100, "energia": +30,
        "txt": "foi no show da Maria e saiu renovado, alegria máxima!"
    },
    "prêmio_inesperado": {
        "nome": "Prêmio Inesperado", "fome": +10, "felicidade": +80, "energia": +5,
        "txt": "ganhou prêmio surpresa do Silvio e quase subiu no palco de emoção!"
    },
    # --------- BOOST TOTAL (TOMORROWLAND) ---------
    "tomorrowland": {
        "nome": "Tomorrowland do Auditório", "fome": +100, "felicidade": +100, "energia": +100,
        "txt": "foi na Tomorrowland e atingiu o ápice da sua vida! TODOS OS STATUS EM 100%!"
    },
    # --------- MAIS VARIAÇÕES E ZOEIRAS ---------
    "banho": {
        "nome": "Banho", "fome": 0, "felicidade": +20, "energia": +5,
        "txt": "tomou banho e saiu cheiroso igual auditório no domingo!"
    },
    "carinho": {
        "nome": "Carinho", "fome": 0, "felicidade": +25, "energia": 0,
        "txt": "recebeu carinho e ficou todo bobo!"
    },
    "brincar_bola": {
        "nome": "Brincar de Bola", "fome": -5, "felicidade": +18, "energia": -10,
        "txt": "jogou bola e fez gol de placa no auditório!"
    },
    "dancinha": {
        "nome": "Dancinha do Silvio", "fome": 0, "felicidade": +22, "energia": -12,
        "txt": "mandou a dancinha e animou todo mundo!"
    },
    "maratona_chaves": {
        "nome": "Maratona de Chaves", "fome": +5, "felicidade": +17, "energia": -7,
        "txt": "maratonou Chaves e riu à beça!"
    },
    "soneca": {
        "nome": "Soneca", "fome": -5, "felicidade": +10, "energia": +35,
        "txt": "tirou uma soneca e acordou novo em folha!"
    },
    "sono_pesado": {
        "nome": "Sono Pesado", "fome": -15, "felicidade": +5, "energia": +50,
        "txt": "dormiu igual o Roque em dia de folga!"
    },
    "noite_pizza": {
        "nome": "Noite da Pizza", "fome": +60, "felicidade": +20, "energia": -5,
        "txt": "comeu pizza até não aguentar mais e ficou de barriga cheia!"
    },
    "piada_bau": {
        "nome": "Piada do Baú", "fome": 0, "felicidade": +12, "energia": +8,
        "txt": "ouviu piada ruim do Gavião e riu por educação!"
    },
    "gastar_dinheiro": {
        "nome": "Gastou Dinheiro à toa", "fome": 0, "felicidade": +45, "energia": -5,
        "txt": "torrrou dinheiro na Shopee e ficou feliz (pelo menos por 5 minutos)!"
    },
    "ganhar_dinheiro": {
        "nome": "Ganhou Dinheiro!", "fome": 0, "felicidade": +60, "energia": +10,
        "txt": "recebeu aquele PIX inesperado, felicidade pura!"
    },
    "boa_acao": {
        "nome": "Boa ação", "fome": 0, "felicidade": +40, "energia": -2,
        "txt": "ajudou um desconhecido e se sentiu melhor pessoa do auditório!"
    },
    "pintar_bobbie": {
        "nome": "Pintar Bobbie Goods", "fome": 0, "felicidade": +28, "energia": -8,
        "txt": "pintou o Bobbie Goods e ficou inspirado, mesmo sujando tudo!"
    },
    "ouvir_musica": {
        "nome": "Ouvir Música", "fome": 0, "felicidade": +20, "energia": +10,
        "txt": "ficou ouvindo música e esqueceu dos boletos!"
    },
    "comprar_shein": {
        "nome": "Comprinhas na Shein", "fome": 0, "felicidade": +35, "energia": -3,
        "txt": "fez compra impulsiva na Shein e já tá esperando o pacote chegar em 40 dias!"
    },
    "cantar": {
        "nome": "Cantar no Auditório", "fome": 0, "felicidade": +24, "energia": -2,
        "txt": "soltou a voz no auditório e virou meme do grupo!"
    },
    "lembrar_pocao_pulo": {
        "nome": "Lembrar da Poção do Pulo", "fome": 0, "felicidade": +16, "energia": +5,
        "txt": "lembrou das memórias da Poção do Pulo e ficou nostálgico!"
    },
        "banho": {
        "nome": "Banho", "fome": 0, "felicidade": +20, "energia": +5,
        "txt": "tomou banho e saiu cheiroso igual auditório no domingo!"
    },
    "banho_leite": {
        "nome": "Banho de Leite", "fome": 0, "felicidade": +25, "energia": +10,
        "txt": "acabou a água! Tomou banho de leite e saiu todo vitaminado (e pegajoso)!"
    },
    "banho_frio": {
        "nome": "Banho Frio", "fome": 0, "felicidade": -10, "energia": +10,
        "txt": "tomou banho frio na raça e agora tá acordado, mas traumatizado!"
    },
    "banho_lama": {
        "nome": "Banho de Lama", "fome": 0, "felicidade": +12, "energia": +12,
        "txt": "entrou no espírito do Ratinho e tomou banho de lama no palco!"
    },
    "banho_premium": {
        "nome": "Banho Premium com Esfoliação", "fome": 0, "felicidade": +40, "energia": +20,
        "txt": "fez um banho premium com esfoliação e ficou com pele de bebê da Tele Sena!"
    },
    "spa": {
        "nome": "Spa Auditório", "fome": 0, "felicidade": +60, "energia": +40,
        "txt": "foi para um spa do auditório e saiu renovado igual participante do programa de domingo!"
    },
}



def aplicar_atividade(pet, atividade):
    atv = ATIVIDADES[atividade]
    pet["fome"] = min(MAX, max(MIN, pet["fome"] + atv["fome"]))
    pet["felicidade"] = min(MAX, max(MIN, pet["felicidade"] + atv["felicidade"]))
    pet["energia"] = min(MAX, max(MIN, pet["energia"] + atv["energia"]))
    return atv["txt"]

# --- RESTANTE DAS FUNÇÕES ORIGINAIS (sem alteração) ---

def load_data():
    if os.path.exists(BICHINHO_PATH):
        with open(BICHINHO_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(BICHINHO_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def criar_pet():
    mascote = random.choice(MASCOTES)
    now = datetime.datetime.now().timestamp()
    return {
        "mascote": mascote,
        "nascimento": now,
        "ultimo_cuidado": now,
        "fome": MAX,
        "felicidade": MAX,
        "energia": MAX,
        "vivo": True
    }

def decair_status(pet):
    agora = datetime.datetime.now().timestamp()
    horas = int((agora - pet['ultimo_cuidado']) // 3600)
    if horas <= 0:
        return
    for atributo in ATRIBUTOS:
        pet[atributo] = max(MIN, pet[atributo] - DECAY_HORA[atributo]*horas)
    pet['ultimo_cuidado'] += horas * 3600
    if (pet['fome'] == 0 or pet['energia'] == 0):
        if 'hora_zerada' not in pet:
            pet['hora_zerada'] = agora
        elif agora - pet['hora_zerada'] >= 24 * 3600:
            pet['vivo'] = False
    else:
        pet.pop('hora_zerada', None)

    return

def alerta_estado_critico(pet):
    mensagens = []
    if pet['fome'] <= 20:
        mensagens.append(f"⚠️ {pet['mascote']['nome']} está MORRENDO DE FOME! Chama o Roque pra trazer um lanche, auditório!")
    if pet['energia'] <= 20:
        mensagens.append(f"⚠️ {pet['mascote']['nome']} está quase desmaiando de cansaço! Se não dormir, vai apresentar programa com o Lombardi!")
    return "\n".join(mensagens)

def pet_status_text(pet):
    barra = lambda v: "[" + "■" * (v//20) + "□" * (5-v//20) + "]"
    return (
        f"{pet['mascote']['nome']} está:\n"
        f"🍖 Fome: {barra(pet['fome'])}\n"
        f"😁 Felicidade: {barra(pet['felicidade'])}\n"
        f"⚡ Energia: {barra(pet['energia'])}\n"
    )

def get_img_path(mascote):
    return os.path.join(PETS_PATH, mascote['img'])

def carregar_eventos():
    if os.path.exists(EVENTOS_PATH):
        with open(EVENTOS_PATH, encoding="utf-8") as f:
            return [l.strip() for l in f if l.strip()]
    return []

def evento_aleatorio(mascote_nome):
    eventos = carregar_eventos()
    if eventos and random.random() < 0.3:  # 30% de chance
        evento = random.choice(eventos)
        return evento.replace("{mascote}", mascote_nome)
    return None

def carregar_interacoes():
    if os.path.exists(INTERACOES_PATH):
        with open(INTERACOES_PATH, encoding="utf-8") as f:
            return json.load(f)
    return []

def sortear_interacao():
    interacoes = carregar_interacoes()
    if interacoes:
        return random.choice(interacoes)
    return None

async def pedir_confirmacao(ctx, pergunta):
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel
    await ctx.send(pergunta)
    try:
        msg = await ctx.bot.wait_for("message", check=check, timeout=30)
        return msg.content.strip().lower() == "confirmar"
    except Exception:
        return False

class Bichinho(commands.Cog):
    """Adote e cuide do mascote virtual do Silvio."""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="bichinho")
    async def bichinho(self, ctx, subcmd=None, *args):
        await self.handle_bichinho(ctx, subcmd, *args)

    @app_commands.command(name="bichinho", description="Adote ou cuide do seu mascote virtual!")
    @app_commands.describe(subcmd="Ação: status, alimentar, brincar, dormir, carinho, banho, abandonar, ranking, visitar, matar", user="Visitar: mencione um usuário")
    async def slash_bichinho(self, interaction: Interaction, subcmd: str = None, user: discord.User = None):
        class DummyCtx:
            async def send(self, *a, **k): await interaction.response.send_message(*a, **k)
            author = interaction.user
            message = type('msg', (), {"mentions": [user]} if user else [])
            bot = interaction.client
        await self.handle_bichinho(DummyCtx(), subcmd, user)
#new
    def _pegar_usuario_alvo(ctx, args):
        # tenta ctx.message.mentions (prefixado) e depois arg[0] (slash)
        if hasattr(ctx, "message") and getattr(ctx.message, "mentions", None):
            return ctx.message.mentions[0]
        if args and isinstance(args[0], discord.User):
            return args[0]
        return None

    async def handle_bichinho(self, ctx, subcmd, *args):
        user_id = str(ctx.author.id)
        data = load_data()
        pet = data.get(user_id)
        now = datetime.datetime.now().timestamp()
        if pet: decair_status(pet)

        if not pet or not pet.get("vivo", True):
            if subcmd not in (None, "", "adotar"):
                await ctx.send("Você não tem bichinho vivo! Use `!!bichinho` para adotar um novo.")
                return
            pet = criar_pet()
            data[user_id] = pet
            save_data(data)
            path = get_img_path(pet['mascote'])
            file = discord.File(path) if os.path.exists(path) else None
            await ctx.send(f"Você adotou o {pet['mascote']['nome']}! {pet['mascote']['personalidade']}", file=file)
            return

        if subcmd in (None, "", "status"):
            txt = pet_status_text(pet)
            path = get_img_path(pet['mascote'])
            file = discord.File(path) if os.path.exists(path) else None
            await ctx.send(txt, file=file)
            alerta = alerta_estado_critico(pet)
            if alerta:
                await ctx.send(alerta)
            if not pet['vivo']:
                await ctx.send(f"💀 {pet['mascote']['nome']} foi morar com o Lombardi e está apresentando o programa das 3 da manhã no auditório celestial! Não deixe o próximo ir pelo mesmo caminho, hein?")
                return
            msg_evento = evento_aleatorio(pet['mascote']['nome'])
            if msg_evento:
                await ctx.send(f"✨ {msg_evento}")
            return
        
                # --- NOVO: ver o pet de outro usuário ---
        if subcmd == "ver":
            target_user = self._pegar_usuario_alvo(ctx, args)
            if not target_user:
                await ctx.send("Mencione ou selecione um usuário para ver o mascote! Ex: `!!bichinho ver @fulano`")
                return

            data = load_data()
            tpet = data.get(str(target_user.id))
            if not tpet:
                await ctx.send(f"{target_user.mention} ainda não adotou um mascote. Chama no `!!bichinho`!")
                return
            if not tpet.get("vivo", True):
                await ctx.send(f"O mascote de {target_user.mention} já partiu pro auditório celestial... 💀")
                return

            # faz o decaimento ANTES de mostrar (sem salvar se preferir ver estado 'congelado')
            decair_status(tpet)
            save_data(data)  # salva o decaimento do alvo também, pra manter coerência

            txt = (
                f"**Mascote de {target_user.mention}**\n"
                + pet_status_text(tpet)
            )
            path = get_img_path(tpet['mascote'])
            file = discord.File(path) if os.path.exists(path) else None
            await ctx.send(txt, file=file)

            alerta = alerta_estado_critico(tpet)
            if alerta:
                await ctx.send(alerta)

            msg_evento = evento_aleatorio(tpet['mascote']['nome'])
            if msg_evento:
                await ctx.send(f"✨ {msg_evento}")
            return


        if subcmd == "alimentar":
            if not pet["vivo"]:
                await ctx.send("Seu mascote não está mais entre nós... Adote um novo!")
                return
            comida = random.choice(["pao_de_queijo", "noite_pizza", "baudelucas","prêmio_inesperado","coxinha", "misto_quente", "brigadeiro", "melancia", "yakissoba", "nhoque", "miojo", "feijoada", "morango_do_amor", "chuchu", "cebola_crua", "figado", "abobora"])
            txt = aplicar_atividade(pet, comida)
            pet["ultimo_cuidado"] = now
            save_data(data)
            await ctx.send(f"O {pet['mascote']['nome']} {txt}")
            msg_evento = evento_aleatorio(pet['mascote']['nome'])
            if msg_evento:
                await ctx.send(f"✨ {msg_evento}")
            return

        if subcmd == "brincar":
            if not pet["vivo"]:
                await ctx.send("Seu mascote não está mais entre nós... Adote um novo!")
                return
            atividade = random.choice(["brincar_bola", "tomorrowland", "abraço_drie", "dancinha", "maratona_chaves", "rolê_drie", "gamer_lucas", "papoterapia_luana", "fofoca_maria", "pintar_bobbie", "ouvir_musica", "cantar", "noite_pizza", "show_maria", "lembrar_pocao_pulo"])
            txt = aplicar_atividade(pet, atividade)
            pet["ultimo_cuidado"] = now
            save_data(data)
            await ctx.send(f"Seu {pet['mascote']['nome']} {txt}")
            msg_evento = evento_aleatorio(pet['mascote']['nome'])
            if msg_evento:
                await ctx.send(f"✨ {msg_evento}")
            return
        
        if subcmd == "tomorrowland":
            if not pet["vivo"]:
                await ctx.send("Seu mascote não está mais entre nós... Adote um novo!")
                return
            txt = aplicar_atividade(pet, "tomorrowland")  # <— aqui estava o bug
            pet["ultimo_cuidado"] = now
            save_data(data)
            await ctx.send(f"{pet['mascote']['nome']} {txt}")
            msg_evento = evento_aleatorio(pet['mascote']['nome'])
            if msg_evento:
                await ctx.send(f"✨ {msg_evento}")
            return


        if subcmd == "dormir":
            if not pet["vivo"]:
                await ctx.send("Seu mascote não está mais entre nós... Adote um novo!")
                return
            atividade = random.choice(["soneca", "sono_pesado", "cafezão_luana"])
            txt = aplicar_atividade(pet, atividade)
            pet["ultimo_cuidado"] = now
            save_data(data)
            await ctx.send(f"{pet['mascote']['nome']} {txt}")
            msg_evento = evento_aleatorio(pet['mascote']['nome'])
            if msg_evento:
                await ctx.send(f"✨ {msg_evento}")
            return

        if subcmd == "carinho":
            if not pet["vivo"]:
                await ctx.send("Seu mascote não está mais entre nós... Adote um novo!")
                return
            atividade = random.choice(["carinho", "abraço_drie", "boa_acao"])
            txt = aplicar_atividade(pet, "carinho")
            pet["ultimo_cuidado"] = now
            save_data(data)
            await ctx.send(f"{pet['mascote']['nome']} {txt}")
            return

        if subcmd == "banho":
            if not pet["vivo"]:
                await ctx.send("Seu mascote não está mais entre nós... Adote um novo!")
                return
            atividade = random.choice(["banho", "banho_leite", "banho_frio", "banho_lama", "banho_premium", "spa"])
            txt = aplicar_atividade(pet, "banho")
            pet["ultimo_cuidado"] = now
            save_data(data)
            await ctx.send(f"{pet['mascote']['nome']} {txt}")
            return

        if subcmd == "abandonar":
            data.pop(user_id, None)
            save_data(data)
            await ctx.send("Você abandonou o mascote... Que dó, auditório!")
            return

        if subcmd == "matar":
            if not pet or not pet.get("vivo", True):
                await ctx.send("Não há mascote vivo para matar. Use `!!bichinho` para adotar um novo.")
                return
            confirm = await pedir_confirmacao(ctx,
                f"😱 Tem certeza que quer mandar o {pet['mascote']['nome']} para o grande auditório celestial?\n"
                f"Se tem coragem mesmo, digite `confirmar` nesta conversa para seguir.")
            if not confirm:
                await ctx.send("Ufa! O mascote foi salvo, auditório. 🙌")
                return
            data.pop(user_id, None)
            save_data(data)
            await ctx.send(
                f"💀 O {pet['mascote']['nome']} partiu para o grande auditório celestial... "
                "Agora ele apresenta o programa das 3 da manhã no além. Não deixe a porta da esperança se fechar para o próximo mascote!"
            )
            return

        if subcmd == "ranking":
            ranking = sorted([(uid, p) for uid, p in load_data().items() if p.get("vivo", False)],
                            key=lambda x: x[1]["felicidade"] + x[1]["energia"] + x[1]["fome"],
                            reverse=True)
            if not ranking:
                await ctx.send("Ninguém no auditório cuida de mascote ainda!")
                return
            texto = "**Ranking dos melhores cuidadores:**\n"
            for pos, (uid, p) in enumerate(ranking[:10], 1):
                texto += f"{pos}º <@{uid}> com {p['mascote']['nome']} (Fome {p['fome']}, Felicidade {p['felicidade']}, Energia {p['energia']})\n"
            await ctx.send(texto)
            return

        if subcmd == "visitar":
            if not pet["vivo"]:
                await ctx.send("Seu mascote não está mais entre nós... Adote um novo!")
                return
            target_user = None
            if hasattr(ctx, "message") and ctx.message.mentions:
                target_user = ctx.message.mentions[0]
            elif args and isinstance(args[0], discord.User):
                target_user = args[0]
            if not target_user:
                await ctx.send("Mencione ou escolha um usuário para visitar!")
                return
            data = load_data()
            tpet = data.get(str(target_user.id))
            if not tpet or not tpet.get("vivo", True):
                await ctx.send("Esse usuário não tem mascote ativo!")
                return
            interacao = sortear_interacao()
            pet1_nome = pet["mascote"]["nome"]
            pet2_nome = tpet["mascote"]["nome"]
            if interacao:
                msg = interacao["msg"].format(pet1=pet1_nome, pet2=pet2_nome)
                efeito = interacao["efeito"]
                for atr, val in efeito.items():
                    pet[atr] = min(MAX, max(MIN, pet.get(atr, 0) + val))
                    tpet[atr] = min(MAX, max(MIN, tpet.get(atr, 0) + val))
                save_data(data)
                gif_path = os.path.join(VISITAS_PATH, interacao["gif"])
                file = discord.File(gif_path) if os.path.exists(gif_path) else None
                await ctx.send(f"🎭 {msg}", file=file)
            else:
                await ctx.send(f"{pet1_nome} visitou {pet2_nome}, mas nada de especial aconteceu no auditório.")
            return

        await ctx.send("Comando desconhecido. Use: status, alimentar, brincar, dormir, carinho, banho, abandonar, ranking, visitar, matar.")

async def setup(bot):
    await bot.add_cog(Bichinho(bot))