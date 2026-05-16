from discord.ext import commands
from discord import app_commands, Interaction
from PIL import Image, ImageDraw, ImageFont
import discord
import io
import requests
import os

MODELO_PATH = "assets/modelosbt.png"         # Seu template limpo (sem textos)
FONTE_MONTSERRAT = "assets/montserrat.ttf"   # Fonte usada no layout

AVATAR_DIAMETRO = 510                        # Tamanho do avatar (pixels)
CENTRO_X = 715                               # Centro do círculo do avatar (pixels)
CENTRO_Y = 450                               # Centro do círculo do avatar (pixels)

class AvatarSBT(commands.Cog):
    """Gera crachá customizado do auditório SBT."""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(
        name="avatarSBT",
        help="Gera seu crachá do auditório SBT! Ex: !!avatarSBT Comercial @user"
    )
    async def avatarSBT(self, ctx, setor: str = "Auditório", user: discord.User = None):
        user = user or ctx.author
        img_bytes = await self.gerar_cracha(user, setor)
        if img_bytes:
            file = discord.File(img_bytes, filename="crachasbt.png")
            await ctx.send(f"🎤 Crachá do auditório SBT para {user.mention}!", file=file)
        else:
            await ctx.send("Não consegui gerar o crachá, auditório!")

    @app_commands.command(
        name="avatarsbt",
        description="Gera seu crachá do auditório SBT!"
    )
    @app_commands.describe(setor="Setor do auditório (opcional)", user="Usuário (opcional)")
    async def slash_avatarsbt(self, interaction: Interaction, setor: str = "Auditório", user: discord.User = None):
        user = user or interaction.user
        img_bytes = await self.gerar_cracha(user, setor)
        if img_bytes:
            file = discord.File(img_bytes, filename="crachasbt.png")
            await interaction.response.send_message(f"🎤 Crachá do auditório SBT para {user.mention}!", file=file)
        else:
            await interaction.response.send_message("Não consegui gerar o crachá, auditório!")

    async def gerar_cracha(self, user, setor):
        try:
            # Baixa avatar do Discord
            url = user.display_avatar.url
            response = requests.get(url)
            avatar = Image.open(io.BytesIO(response.content)).convert("RGBA")
            avatar = avatar.resize((AVATAR_DIAMETRO, AVATAR_DIAMETRO))

            # Avatar circular
            mask = Image.new('L', avatar.size, 0)
            draw = ImageDraw.Draw(mask)
            draw.ellipse((0, 0, AVATAR_DIAMETRO, AVATAR_DIAMETRO), fill=255)
            avatar.putalpha(mask)

            # Abre template base
            modelo = Image.open(MODELO_PATH).convert("RGBA")

            # Cola avatar centralizado no círculo
            x_avatar = CENTRO_X - AVATAR_DIAMETRO // 2
            y_avatar = CENTRO_Y - AVATAR_DIAMETRO // 2
            modelo.paste(avatar, (x_avatar, y_avatar), avatar)

            # Dados personalizados
            primeiro_nome = user.display_name.split(" ")[0]
            username = f"{user.name}#{user.discriminator}"

            # Fontes grandes para destaque
            font_nome = ImageFont.truetype(FONTE_MONTSERRAT, size=64)    # #NOME (azul)
            font_funcao = ImageFont.truetype(FONTE_MONTSERRAT, size=36)  # Anal. de Qualidade
            font_info = ImageFont.truetype(FONTE_MONTSERRAT, size=28)    # userdiscord, setor, telefone

            draw = ImageDraw.Draw(modelo)

            # Escreve #NOME centralizado (exemplo y=800)
            draw.text((modelo.width // 2, 800), f"#{primeiro_nome}", font=font_nome, fill="#0964d8", anchor="mm")
            # Escreve Anal. de Qualidade
            draw.text((modelo.width // 2, 870), "Anal. de Qualidade", font=font_funcao, fill="#989898", anchor="mm")
            # userdiscord, setor, telefone (na caixa inferior, ajuste y se quiser)
            draw.text((modelo.width // 2, 990), username, font=font_info, fill="#737373", anchor="mm")
            draw.text((modelo.width // 2, 1040), setor, font=font_info, fill="#737373", anchor="mm")
            draw.text((modelo.width // 2, 1090), "4002-8922", font=font_info, fill="#737373", anchor="mm")

            # Salva em bytes
            output = io.BytesIO()
            modelo.save(output, format="PNG")
            output.seek(0)
            return output
        except Exception as e:
            print("Erro ao gerar crachá:", e)
            return None

async def setup(bot):
    await bot.add_cog(AvatarSBT(bot))
