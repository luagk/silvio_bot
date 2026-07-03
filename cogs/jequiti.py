import discord
from discord.ext import commands, tasks
import random
import os
import datetime
import asyncio

JEQUITI_ROLE = "Consultor Jequiti"
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
JEQUITI_IMAGES_PATH  = os.path.join(BASE_DIR, "assets", "jequiti")
JEQUITI_COOLDOWN_HOURS = 3  # em horas!! ex: 48 = 2 dias

# Use um arquivo ou banco para guardar a última data, aqui exemplo simples com arquivo
COOLDOWN_FILE = "jequiti_last_scare.txt"

def get_last_scare_time():
    try:
        with open(COOLDOWN_FILE, "r") as f:
            return datetime.datetime.fromisoformat(f.read().strip())
    except Exception:
        return datetime.datetime.min

def set_last_scare_time():
    with open(COOLDOWN_FILE, "w") as f:
        f.write(datetime.datetime.now().isoformat())

class Jequiti(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.jequiti_autoscare.start()

    def cog_unload(self):
        self.jequiti_autoscare.cancel()

    def get_jequiti_image(self):
        images = [os.path.join(JEQUITI_IMAGES_PATH, f) for f in os.listdir(JEQUITI_IMAGES_PATH)]
        return random.choice(images)

    async def scare(self, channel, user: discord.Member):
        image = self.get_jequiti_image()
        await channel.send(f"JEQUITI 👁️✨ {user.mention}", file=discord.File(image))

    # Comando manual
    @commands.command(name="jequiti")
    async def jequiti(self, ctx, user: discord.Member = None):
        if not user:
            # Escolhe alguém aleatório com cargo
            role = discord.utils.get(ctx.guild.roles, name=JEQUITI_ROLE)
            if not role:
                await ctx.send("Nenhum Consultor Jequiti encontrado!")
                return
            members = [m for m in ctx.guild.members if role in m.roles]
            if not members:
                await ctx.send("Ninguém com o cargo Consultor Jequiti!")
                return
            user = random.choice(members)
        else:
            # Checa se tem o cargo
            if JEQUITI_ROLE not in [r.name for r in user.roles]:
                await ctx.send(f"{user.mention} não é Consultor Jequiti! Só pode assustar consultor.")
                return

        await self.scare(ctx.channel, user)

    # Tarefa automática (checa uma vez por dia)
    @tasks.loop(hours=24)
    async def jequiti_autoscare(self):
        # Raridade: só roda se passou cooldown E sorteia se vai acontecer (ex: 50% chance)
        if datetime.datetime.now() - get_last_scare_time() < datetime.timedelta(hours=JEQUITI_COOLDOWN_HOURS):
            return

        # 50% de chance de acontecer
        if random.random() > 0.5:
            return

        # Escolhe um servidor, um canal e um membro aleatório com cargo
        for guild in self.bot.guilds:
            role = discord.utils.get(guild.roles, name=JEQUITI_ROLE)
            if not role:
                continue
            members = [m for m in guild.members if role in m.roles and not m.bot]
            if not members:
                continue

            user = random.choice(members)
            # Canal aleatório onde o usuário tem permissão
            text_channels = [c for c in guild.text_channels if c.permissions_for(guild.me).send_messages]
            if not text_channels:
                continue
            channel = random.choice(text_channels)
            await self.scare(channel, user)
            set_last_scare_time()
            break  # só 1 susto por ciclo

    @jequiti_autoscare.before_loop
    async def before_jequiti_autoscare(self):
        await self.bot.wait_until_ready()


async def setup(bot):
    await bot.add_cog(Jequiti(bot))
