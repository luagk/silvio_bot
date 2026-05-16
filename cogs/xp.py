from discord.ext import commands
import json
import os

XP_FILE = "xp_data.json"

def load_xp():
    if os.path.exists(XP_FILE):
        with open(XP_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_xp(data):
    with open(XP_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def get_badge(xp):
    if xp >= 1000:
        return "👑 Rainha/Rei do Auditório"
    elif xp >= 500:
        return "🏆 Campeão do Jequiti"
    elif xp >= 250:
        return "🎤 Xaropinho da Semana"
    elif xp >= 100:
        return "🎫 Tele Senador"
    else:
        return "🙋 Auditório em Treinamento"

class XP(commands.Cog, name="XP"):
    """Sistema de Pontuação, XP e Ranking do Auditório."""

    def __init__(self, bot):
        self.bot = bot
        self.xpdata = load_xp()

    @commands.Cog.listener()
    async def on_message(self, message):
        # Ignora mensagens do próprio bot
        if message.author.bot:
            return
        user_id = str(message.author.id)
        self.xpdata[user_id] = self.xpdata.get(user_id, 0) + 5  # 5 pontos por mensagem
        save_xp(self.xpdata)
        #await self.bot.process_commands(message)  # NÃO esqueça disso!

    @commands.command(
        help="Mostra o ranking do auditório (os que mais mandam mensagem no mês)."
    )
    async def ranking(self, ctx):
        if not self.xpdata:
            await ctx.send("Ninguém no auditório tem XP ainda!")
            return
        sorted_xp = sorted(self.xpdata.items(), key=lambda x: x[1], reverse=True)
        texto = "**🏆 Ranking do Auditório:**\n"
        for pos, (uid, xp) in enumerate(sorted_xp[:10], start=1):
            membro = ctx.guild.get_member(int(uid))
            nome = membro.display_name if membro else f"<@{uid}>"
            texto += f"{pos}º {nome}: {xp} XP {get_badge(xp)}\n"
        await ctx.send(texto)

    @commands.command(
        help="Veja sua pontuação no auditório e seu título! Use: !!xp"
    )
    async def xp(self, ctx):
        user_id = str(ctx.author.id)
        xp = self.xpdata.get(user_id, 0)
        badge = get_badge(xp)
        await ctx.send(f"Você tem {xp} XP! Seu título: {badge}")

async def setup(bot):
    await bot.add_cog(XP(bot))

