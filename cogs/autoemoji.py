from discord.ext import commands
import random

EMOJIS = [
    "💸", "🟩", "🦝", "🚪", "🎤", "🗣️", "🪂", "🎁", "🎲", "🥳", "😂", "🤡", "🤔", "😜", "🤩",
    "👏", "🤑", "🙌", "👑", "📺", "🪙", "🥸", "👋", "🎬", "🚨", "💥", "🤷", "😲", "🌙", "🦄"
]

class AutoEmoji(commands.Cog, name="Auto-Emoji"):
    """Reage com emoji aleatório a mensagens do chat, incluindo customizados!"""

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return
        # 40% de chance de reagir
        if random.random() < 0.40:
            # pega emojis customizados do servidor
            custom_emojis = list(message.guild.emojis)
            # junta tudo
            todos_emojis = EMOJIS + custom_emojis if custom_emojis else EMOJIS
            emoji = random.choice(todos_emojis)
            try:
                await message.add_reaction(emoji)
            except Exception as e:
                print(f"Erro ao reagir com emoji: {e}")

async def setup(bot):
    await bot.add_cog(AutoEmoji(bot))
