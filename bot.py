import discord
from discord.ext import commands
import os
import asyncio
import random
from toggle_utils import FUNCOES, toggle_funcao
from dotenv import load_dotenv

load_dotenv()

if not discord.opus.is_loaded():
    discord.opus.load_opus('/opt/homebrew/lib/libopus.dylib')


intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True
intents.members = True

bot = commands.Bot(command_prefix='!!', intents=intents)

initial_extensions = [
    #'cogs.audio',
    'cogs.texto',
    'cogs.xp',
    'cogs.autoemoji',
    #'cogs.invasor',
    'cogs.verdadeirofalso',
    'cogs.resolve',
    #'cogs.avatar',
    'cogs.melancia',
    'cogs.qual_musica',
    #'cogs.lucas',
    'cogs.casos_familia',
    'cogs.mencao',
    'cogs.farpas',
    #'cogs.avatarsbt',
    'cogs.relogio',
    'cogs.bacon',
    'cogs.bichinho1',
    #'cogs.avisos',
    'cogs.jequiti',
    'cogs.troca',
    'cogs.convoca'
    #'cogs.djset',
    #'cogs.silvioia'
]

@bot.command()
async def toggle(ctx, funcao: str):
    funcao = funcao.lower()
    if funcao not in FUNCOES:
        await ctx.send(f"Função inválida! Use: {' | '.join(FUNCOES)}")
        return

    novo_estado = toggle_funcao(ctx.guild.id, funcao)

    status = "LIGADA" if novo_estado else "DESLIGADA"
    frases = [
        f"Atenção, atenção! Função **{funcao}** agora está **{status}**!",
        f"Silvio avisa: **{funcao}** foi {'ativada' if novo_estado else 'desativada'} no auditório!",
        f"Quem quer dinheiro? Só quem está com **{funcao}** {'ligada' if novo_estado else 'desligada'}!"
    ]
    await ctx.send(random.choice(frases))

async def load_extensions():
    for ext in initial_extensions:
        await bot.load_extension(ext)

@bot.event
async def on_ready():
    print(f'Bot {bot.user} está online!')
    try:
        synced = await bot.tree.sync()
        print(f"Slash commands sincronizados: {len(synced)}")
    except Exception as e:
        print(f"Erro ao sincronizar slash commands: {e}")

async def main():
    async with bot:
        await load_extensions()
        await bot.start(os.getenv('DISCORD_TOKEN'))

if __name__ == '__main__':
    asyncio.run(main())