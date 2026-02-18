import discord
from discord.ext import commands
from discord.ui import View, Button
from datetime import datetime, timezone, timedelta
import asyncio
import os  # para pegar token seguro do Railway

# =============================
# Token seguro via variável de ambiente
TOKEN = os.getenv("TOKEN")
CANAL_SUPORTE_ID = 1470942965458272337  # Canal de suporte onde o painel será enviado
CARGO_SUPPORT_ID = 1470618672337784892  # Cargo Support que será dado ao usuário
# =============================

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# -------------------------------
def hora_brasilia():
    return datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=-3)))

# -------------------------------
class FecharTicketButton(Button):
    def __init__(self):
        super().__init__(label="Fechar Ticket", style=discord.ButtonStyle.red, custom_id="fechar_ticket")

    async def callback(self, interaction: discord.Interaction):
        if interaction.user.guild_permissions.manage_channels or CARGO_SUPPORT_ID in [r.id for r in interaction.user.roles]:
            canal = interaction.channel
            await interaction.response.send_message("Ticket encerrado. O canal será deletado em 5 segundos...", ephemeral=True)
            await asyncio.sleep(5)
            await canal.delete()
        else:
            await interaction.response.send_message("❌ Apenas suporte pode fechar o ticket.", ephemeral=True)

# -------------------------------
class CriarTicketButton(Button):
    def __init__(self, titulo, subtitulo, emoji, custom_id):
        super().__init__(label=titulo, style=discord.ButtonStyle.green, emoji=emoji, custom_id=custom_id)
        self.subtitulo = subtitulo

    async def callback(self, interaction: discord.Interaction):
        usuario = interaction.user
        guild = interaction.guild
        nome_canal = f"ticket-{usuario.name}".lower()

        # Evita duplicidade
        existing_channel = discord.utils.get(guild.text_channels, name=nome_canal)
        if existing_channel:
            await interaction.response.send_message(
                f"Você já tem um ticket aberto: {existing_channel.mention}", ephemeral=True
            )
            return

        # Cria canal privado
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            usuario: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }
        canal_ticket = await guild.create_text_channel(
            name=nome_canal,
            overwrites=overwrites,
            topic=f"Ticket de {usuario} - {self.label}"
        )

        # Dá o cargo Support
        cargo_support = guild.get_role(CARGO_SUPPORT_ID)
        if cargo_support:
            try:
                await usuario.add_roles(cargo_support)
            except:
                pass

        # Mensagem no canal do ticket
        embed_ticket = discord.Embed(
            title="Theuzin Store / Atendimento",
            description=f"{usuario.mention}, nosso suporte já vai te atender.\n\nEnquanto isso descreva seu problema ou dúvida para dar continuidade ao atendimento.",
            color=discord.Color.from_rgb(255, 0, 0)
        )

        # Adiciona a thumbnail da logo
        embed_ticket.set_thumbnail(url="https://cdn.discordapp.com/attachments/1472336292606906568/1473542807364047002/LOGO_TheuzinffStore.webp")

        view_ticket = View(timeout=None)
        view_ticket.add_item(FecharTicketButton())
        await canal_ticket.send(embed=embed_ticket, view=view_ticket)

        # Mensagem de confirmação para o usuário
        view_confirm = View(timeout=None)
        ir_button = Button(label="Ir ao Ticket", style=discord.ButtonStyle.link, url=canal_ticket.jump_url)
        view_confirm.add_item(ir_button)
        await interaction.response.send_message(
            content=f"🎫 Ticket criado com sucesso! Canal: {canal_ticket.mention}",
            view=view_confirm,
            ephemeral=True
        )

# -------------------------------
class SuporteView(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(CriarTicketButton("Central de Atendimento", "Clique Aqui Para Solicitar Suporte", "📩", "ticket_central"))
        self.add_item(CriarTicketButton("Suporte Android", "Clique Aqui Para Receber Sua Key", "🤖", "ticket_android"))
        self.add_item(CriarTicketButton("Suporte iPhone", "Clique Aqui Para Receber Sua Key", "🍏", "ticket_iphone"))

# -------------------------------
@bot.event
async def on_ready():
    bot.add_view(SuporteView())
    print(f"{bot.user} está online!")

    # Envia painel automático se não existir
    canal = bot.get_channel(CANAL_SUPORTE_ID)
    if canal:
        async for msg in canal.history(limit=50):
            if msg.author == bot.user:
                print("✅ Painel de suporte já existe.")
                break
        else:
            embed = discord.Embed(
                title="🛎️ Central de Atendimento",
                description=(
                    "Para iniciar o seu atendimento, escolha um setor e clique no botão correspondente.\n\n"
                    "**Horário de Atendimento:**\n08:00 às 22:00"
                ),
                color=discord.Color.from_rgb(255, 0, 0)
            )
            embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1472336292606906568/1473542807364047002/LOGO_TheuzinffStore.webp")
            await canal.send(embed=embed, view=SuporteView())
            print("🚀 Painel de suporte enviado.")

bot.run(TOKEN)
