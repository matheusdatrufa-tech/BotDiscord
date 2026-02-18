import discord
import os
from discord.ext import commands

# Pega o token direto da variável de ambiente (não precisa de .env)
TOKEN = os.getenv("TOKEN")

# ID do canal onde os termos vão ser enviados
canal_termos_id = 1470070284383027323

# Configurações do bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} está online!')
    await bot.wait_until_ready()
    await enviar_termos_automatico()

async def enviar_termos_automatico():
    canal = bot.get_channel(canal_termos_id)
    if canal:
        embed = discord.Embed(
            title="📜 Termos e Condições – Theuzin Store",
            description="Leia atentamente todas as informações antes de realizar sua compra.",
            color=discord.Color.from_rgb(255, 0, 0)
        )
        # Adiciona os campos principais
        embed.add_field(
            name="🛒 Entrega Automática",
            value=(
                "Todas as entregas são realizadas de forma 100% automática.\n"
                "Após a confirmação do pagamento pelo sistema, o produto será liberado imediatamente no servidor."
            ),
            inline=False
        )
        embed.add_field(
            name="⚠️ Atenção",
            value=(
                "Certifique-se de inserir as informações corretamente no momento da compra para evitar atrasos."
            ),
            inline=False
        )
        embed.add_field(
            name="💳 Política de Reembolso",
            value=(
                "Não realizamos reembolsos após a entrega do produto digital.\n\n"
                "O reembolso poderá ser considerado apenas se:\n"
                "• O produto não corresponder ao anunciado.\n"
                "• O produto apresentar falha técnica que impeça totalmente o uso.\n"
                "• O erro for comprovadamente do sistema.\n\n"
                "Compras feitas por engano ou falta de atenção não são reembolsáveis."
            ),
            inline=False
        )
        embed.add_field(
            name="🛡 Nossa Garantia",
            value=(
                "✔ Produtos testados antes da liberação.\n"
                "✔ Entrega rápida e automática.\n"
                "✔ Atendimento organizado via ticket.\n"
                "✔ Transparência total nas informações."
            ),
            inline=False
        )
        embed.add_field(
            name="🎫 Suporte",
            value=(
                "Em caso de dúvidas ou problemas relacionados à sua compra:\n"
                "➡ Abra um ticket no canal ⁠⛔・suporte\n\n"
                "Nossa equipe responderá o mais rápido possível."
            ),
            inline=False
        )
        embed.set_footer(text="Theuzin Store • Segurança e Qualidade 🛒")
        await canal.send(embed=embed)
        print("✅ Termos enviados com sucesso!")
    else:
        print("❌ Canal não encontrado.")

bot.run(TOKEN)
