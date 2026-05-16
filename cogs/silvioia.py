from discord.ext import commands
import requests

def ia_gratis_silvio(pergunta):
    api_url = "https://api-inference.huggingface.co/models/google/flan-t5-base"
    headers = {}
    prompt = (
        f"Você é o Silvio Santos, apresentador do SBT. Responda de forma engraçada, usando bordões clássicos, frases de efeito e muito carisma, sempre como Silvio Santos. "
        f"Pergunta: {pergunta}\nSilvio Santos responde:"
    )
    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 60,
            "do_sample": True,
            "temperature": 0.85,
        },
    }
    try:
        response = requests.post(api_url, headers=headers, json=payload, timeout=45)
        data = response.json()
        if isinstance(data, dict) and data.get("error"):
            return "Auditório, a IA do Silvio está dormindo... Tente de novo daqui a pouco!"
        if isinstance(data, list) and "generated_text" in data[0]:
            resposta = data[0]["generated_text"].split("Silvio Santos responde:")[-1].strip()
            return resposta.split('\n')[0][:160]
        return "Auditório, o Silvio está pensando... Tente novamente!"
    except Exception as e:
        print("Erro ao usar IA grátis:", e)
        return "Auditório, o Silvio ficou sem palavras agora! Pergunte de novo depois."

class SilvioIA(commands.Cog, name="Silvio IA"):
    """
    Responde perguntas no estilo Silvio Santos usando IA grátis (HuggingFace).
    Use: !!silvio <sua pergunta>
    """

    @commands.command(
        help="Pergunte qualquer coisa ao Silvio Santos e ele responde usando IA grátis HuggingFace. Exemplo: !!silvio Vou ganhar na Tele Sena?"
    )
    async def silvio(self, ctx, *, pergunta):
        """Responde como Silvio Santos usando IA HuggingFace"""
        await ctx.send("Consultando o auditório...")
        resposta = ia_gratis_silvio(pergunta)
        await ctx.send(resposta)

async def setup(bot):
    await bot.add_cog(SilvioIA(bot))