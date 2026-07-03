from discord.ext import commands
import discord

class Convocacao(commands.Cog, name="Convocacao"):
    """
    Convoca membros com cargo específico via DM para o voice chat.
    """

    def __init__(self, bot):
        self.bot = bot
        self.cargo_nome = "Consultor Jequiti"

    @commands.command(
        help="Convoca todos os 'consultor jequiti' via DM pro voice. Use: !!convocar [mensagem opcional]"
    )
    @commands.has_permissions(administrator=True)  # só admin pode convocar
    async def convocar(self, ctx, *, mensagem=None):
        cargo = discord.utils.get(ctx.guild.roles, name=self.cargo_nome)

        if not cargo:
            await ctx.send(f"Cargo '{self.cargo_nome}' não encontrado no servidor!")
            return

        membros_com_cargo = [m for m in ctx.guild.members if cargo in m.roles and not m.bot]

        if not membros_com_cargo:
            await ctx.send("Nenhum membro com esse cargo encontrado.")
            return

        msg_padrao = mensagem or "Vem pra cá, vem pra cá, auditório! O Silvio tá chamando no palco!"

        enviados = []
        falhos = []

        for membro in membros_com_cargo:
            try:
                await membro.send(
                    f"📢 **Convocação do Silvio Santos!**\n\n"
                    f"{msg_padrao}\n\n"
                    f"_(Servidor: {ctx.guild.name})_"
                )
                enviados.append(membro.display_name)
            except discord.Forbidden:
                falhos.append(membro.display_name)  # DM fechada

        resposta = f"DM enviada pra: {', '.join(enviados)}" if enviados else "Nenhuma DM enviada."
        if falhos:
            resposta += f"\n Não foi possível enviar pra: {', '.join(falhos)} (DM fechada)"

        await ctx.send(resposta)

    @convocar.error
    async def convocar_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.send("Só administrador pode convocar o auditório!")
        
    @commands.command(
        help="Convoca um membro específico via DM. Use: !!convocar_um @usuario [mensagem opcional]"
    )
    @commands.has_permissions(administrator=True)
    async def convocar_um(self, ctx, membro: discord.Member, *, mensagem=None):
        msg_padrao = mensagem or "Vem pra cá, vem pra cá, auditório! O Silvio tá chamando no palco!"

        try:
            await membro.send(
                f"📢 **Convocação do Silvio Santos!**\n\n"
                f"{msg_padrao}\n\n"
                f"_(Servidor: {ctx.guild.name})_"
            )
            await ctx.send(f"DM enviada pra {membro.display_name}!")
        except discord.Forbidden:
            await ctx.send(f"Não consegui enviar DM pra {membro.display_name} (DM fechada).")

    @convocar_um.error
    async def convocar_um_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.send("Só administrador pode convocar!")
        elif isinstance(error, commands.MemberNotFound):
            await ctx.send("Membro não encontrado. Tenta mencionar com @.")


async def setup(bot):
    await bot.add_cog(Convocacao(bot))