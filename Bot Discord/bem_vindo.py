import discord
from discord.ext import commands
from datetime import datetime, timezone, timedelta
import os  # necessário para pegar o token seguro do Railway

# =============================
# Token seguro via variável de ambiente
TOKEN = os.getenv("TOKEN")
CANAL_BEM_VINDO_ID = 1472282888224378911  # seu canal de boas-vindas
# =============================

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Função para pegar horário de Brasília
def hora_brasilia():
    return datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=-3)))

# -------------------------------
@bot.event
async def on_member_join(member):
    canal = bot.get_channel(CANAL_BEM_VINDO_ID)
    if canal:
        total_membros = member.guild.member_count

        embed = discord.Embed(
            title=f"🎉 Bem-vindo ao servidor, {member.mention}!",  # menciona o usuário
            description=(
                f"Agora somos **{total_membros} membros** 🚀\n\n"
                f"Não se esqueça de se verificar no servidor para ter acesso completo!"
            ),
            color=discord.Color.from_rgb(255, 0, 0)
        )

        # Thumbnail da sua logo permanente
        embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1472336292606906568/1473542807364047002/LOGO_TheuzinffStore.webp")
        
        embed.set_footer(
            text=f"Conta criada em: {hora_brasilia().strftime('%d/%m/%Y %H:%M:%S')}"
        )

        # Mensagem apenas para o novo membro
        await canal.send(content=f"{member.mention}", embed=embed)

# -------------------------------
@bot.event
async def on_ready():
    print(f"{bot.user} está online!")

# -------------------------------
bot.run(TOKEN)
