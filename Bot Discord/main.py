import discord
from discord.ext import commands
from datetime import datetime
import os  # necessário para pegar o token do Railway

# Token seguro via variável de ambiente
TOKEN = os.getenv("TOKEN")

# IDs
CANAL_VERIFICACAO_ID = 1470931639684300880
CANAL_LOG_ID = 1472336292606906568
CARGO_MEMBERS_ID = 1470618234750369813
CARGO_CLIENTE_ID = 1470620919142813697

# Intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


class VerificacaoView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="Verificar Agora",
        style=discord.ButtonStyle.danger,
        custom_id="botao_verificacao"
    )
    async def verificar(self, interaction: discord.Interaction, button: discord.ui.Button):

        cargo1 = interaction.guild.get_role(CARGO_MEMBERS_ID)
        cargo2 = interaction.guild.get_role(CARGO_CLIENTE_ID)

        if cargo1 in interaction.user.roles:
            await interaction.response.send_message(
                "Você já está verificado ✅",
                ephemeral=True
            )
            return

        try:
            await interaction.user.add_roles(cargo1, cargo2)

            await interaction.response.send_message(
                "🎉 Verificação concluída! Você agora tem acesso completo ao servidor.",
                ephemeral=True
            )

            # 📩 Mensagem privada automática
            try:
                await interaction.user.send(
                    "🎉 **Bem-vindo!**\n\n"
                    "Sua verificação foi concluída com sucesso.\n"
                    "Agora você tem acesso completo ao servidor.\n\n"
                    "Aproveite sua experiência!"
                )
            except:
                pass

            # 📊 Log privado com data e hora formatadas
            canal_log = bot.get_channel(CANAL_LOG_ID)

            if canal_log:
                agora = datetime.now()
                data_formatada = agora.strftime("%d/%m/%Y")
                hora_formatada = agora.strftime("%H:%M:%S")

                embed_log = discord.Embed(
                    title="✅ Novo usuário verificado",
                    color=discord.Color.from_rgb(255, 0, 0)
                )

                embed_log.add_field(
                    name="👤 Usuário",
                    value=f"{interaction.user} ({interaction.user.mention})",
                    inline=False
                )

                embed_log.add_field(
                    name="🆔 ID",
                    value=interaction.user.id,
                    inline=False
                )

                embed_log.add_field(
                    name="📅 Data",
                    value=data_formatada,
                    inline=True
                )

                embed_log.add_field(
                    name="⏰ Hora",
                    value=hora_formatada,
                    inline=True
                )

                await canal_log.send(embed=embed_log)

        except Exception as e:
            await interaction.response.send_message(
                "❌ Não consegui dar os cargos. Verifique as permissões do bot.",
                ephemeral=True
            )
            print("Erro ao dar cargos:", e)


@bot.event
async def on_ready():
    print(f'{bot.user} está online!')

    bot.add_view(VerificacaoView())

    canal = bot.get_channel(CANAL_VERIFICACAO_ID)

    if not canal:
        print("❌ Canal de verificação não encontrado.")
        return

    # Impedir painel duplicado
    async for mensagem in canal.history(limit=50):
        if mensagem.author == bot.user:
            print("✅ Painel já existe. Não será enviado novamente.")
            return

    embed = discord.Embed(
        title="🔐 Sistema de Verificação",
        description=(
            "Devido ataques em servidores, criamos uma verificação para manter todos seguros.\n\n"
            "Clique no botão abaixo para se verificar e garantir sua segurança.\n\n"
            "**Como funciona:**\n"
            "• Clique no botão abaixo\n"
            "• Complete a verificação\n"
            "• Aguarde a confirmação\n\n"
            "Após a verificação, você terá acesso completo ao servidor!"
        ),
        color=discord.Color.from_rgb(255, 0, 0)
    )

    # Thumbnail da sua logo permanente
    embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1472336292606906568/1473542807364047002/LOGO_TheuzinffStore.webp")
    embed.set_footer(text="Sistema automático de verificação")

    mensagem = await canal.send(embed=embed, view=VerificacaoView())
    await mensagem.pin()

    print("🚀 Painel enviado e fixado com sucesso.")


bot.run(TOKEN)
