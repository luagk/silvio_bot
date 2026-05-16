import discord
import random
import os
from discord.ext import commands

class Troca(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.assets_dir = os.path.join(self.base_dir, '..', 'assets')
        # Guarda IDs das mensagens de troca para só responder a elas
        self.ultimas_trocas = set()

    def carregar_lista(self, arquivo):
        caminho = os.path.join(self.assets_dir, arquivo)
        try:
            with open(caminho, "r", encoding="utf-8") as f:
                return [linha.strip() for linha in f if linha.strip()]
        except FileNotFoundError:
            return []

    @commands.command(name="troca")
    async def troca(self, ctx):
        lista_a = self.carregar_lista("coisas_a.txt")
        lista_b = self.carregar_lista("coisas_b.txt")
        if not lista_a or not lista_b:
            await ctx.send("Ô loco, as listas de trocas não estão prontas! Chama o auditório pra ajudar.")
            return
        
        coisa1 = random.choice(lista_a)
        coisa2 = random.choice(lista_b)
        
        frases = [
            f"Ô, auditório! Você troca **{coisa1}** por **{coisa2}**? Responde aí: sim, não ou aceita?",
            f"E agora, minha gente... Troca **{coisa1}** por **{coisa2}** ou fica com o que tem?",
            f"Topa a troca: **{coisa1}** por **{coisa2}**? Eu quero ver quem tem coragem, hein!",
            f"Quem vai arriscar? Troca **{coisa1}** por **{coisa2}**? O que vocês acham, auditório?",
            f"Se fosse você, trocava **{coisa1}** por **{coisa2}**? Responde aí, não tem pegadinha não!"
        ]
        mensagem = random.choice(frases)

        mensagem += "\n\nReaja com 👍 ou 👎, ou responda no chat!"

        msg = await ctx.send(mensagem)
        await msg.add_reaction("👍")
        await msg.add_reaction("👎")

        # Salva o id dessa mensagem para responder apenas a ela
        self.ultimas_trocas.add(msg.id)

    @commands.Cog.listener()
    async def on_reaction_add(self, reaction, user):
        # Ignora reações do próprio bot
        if user.bot:
            return

        # Só responde se a reação for em uma mensagem gerada pelo comando troca
        if reaction.message.id in self.ultimas_trocas:
            # Só responde se for joinha ou joinha pra baixo
            if reaction.emoji == "👍":
                respostas = [
                    "Parabéns, auditório! Essa foi digna do baú!",
                    "Bela escolha! O Silvio aprovaria.",
                    "O auditório enlouqueceu com essa decisão!",
                    "Você é daqueles que arrisca, hein? Palmas pra você!",
                    "Sensacional! Mais corajoso que o Roque!",
                ]
                await reaction.message.channel.send(f"{user.mention} {random.choice(respostas)}")
                # Remove o id para não responder várias vezes na mesma mensagem
                self.ultimas_trocas.remove(reaction.message.id)
            elif reaction.emoji == "👎":
                respostas = [
                    "Ih, arregou! Assim não ganha a TeleSena.",
                    "Rejeitou a troca? Vai perder a chance do baú!",
                    "Poxa, pensei que você era mais audacioso, auditório.",
                    "Assim o Silvio chora, hein!",
                    "Fugiu do desafio! Que penaaa!",
                ]
                await reaction.message.channel.send(f"{user.mention} {random.choice(respostas)}")
                self.ultimas_trocas.remove(reaction.message.id)

async def setup(bot):
    await bot.add_cog(Troca(bot))
