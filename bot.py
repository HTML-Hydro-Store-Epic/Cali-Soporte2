import discord
from discord import app_commands
from discord.ext import commands
from datetime import datetime
import os

# Obtener el token de las variables de entorno de Railway
TOKEN = os.getenv('DISCORD_TOKEN')

if not TOKEN:
    print("❌ ERROR: No se encontró el token de Discord")
    print("💡 Asegúrate de configurar la variable de entorno DISCORD_TOKEN en Railway")
    exit(1)

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Canal donde se enviarán los reportes (usando variable de entorno)
REPORT_CHANNEL_ID = int(os.getenv('REPORT_CHANNEL_ID', '1427380537173086249'))

@bot.event
async def on_ready():
    print(f'✅ Bot conectado como {bot.user}')
    print(f'🆔 ID: {bot.user.id}')
    print(f'📊 Servidores: {len(bot.guilds)}')
    print(f'🌐 Railway Deployment - Online')
    
    try:
        synced = await bot.tree.sync()
        print(f'✅ Comandos slash sincronizados: {len(synced)}')
        for cmd in synced:
            print(f'   - /{cmd.name}')
    except Exception as e:
        print(f'❌ Error sincronizando comandos: {e}')

    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="Soporte | Cali ROleplay | By: Gost"))

# COMANDO SLASH /tienda
@bot.tree.command(name="tienda", description="Tienda oficial de CalirpShop")
async def tienda(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🛒 TIENDA OFICIAL - CalirpShop",
        description="¡Bienvenido a nuestra tienda oficial! Encuentra los mejores productos aquí.",
        color=0x00ff00
    )
    
    embed.add_field(
        name="🌐 **Enlace directo**",
        value="[**Haz clic aquí para visitar la tienda**](https://calirpshop.kesug.com/)",
        inline=False
    )
    
    view = discord.ui.View()
    view.add_item(discord.ui.Button(
        label="🛒 Ir a la Tienda", 
        url="https://calirpshop.kesug.com/", 
        style=discord.ButtonStyle.link
    ))
    
    await interaction.response.send_message(embed=embed, view=view)

# COMANDO SLASH /reportar
@bot.tree.command(name="reportar", description="Reportar a un usuario")
async def reportar(interaction: discord.Interaction):
    """Sistema de reportes con modal"""
    
    class ReportModal(discord.ui.Modal, title='🚨 Reportar Usuario'):
        usuario = discord.ui.TextInput(
            label='Usuario a reportar',
            placeholder='Ej: @usuario o Usuario#1234',
            required=True,
            max_length=100
        )
        
        nombre_ic = discord.ui.TextInput(
            label='Nombre en el juego (IC)',
            placeholder='Ej: Juan Pérez',
            required=True,
            max_length=50
        )
        
        razon = discord.ui.TextInput(
            label='Razón del reporte',
            placeholder='Describe detalladamente lo que sucedió...',
            style=discord.TextStyle.paragraph,
            required=True,
            max_length=1000
        )
        
        pruebas = discord.ui.TextInput(
            label='Enlaces de pruebas (opcional)',
            placeholder='Enlaces de imágenes, videos, etc...',
            style=discord.TextStyle.paragraph,
            required=False,
            max_length=500
        )

        async def on_submit(self, interaction: discord.Interaction):
            embed = discord.Embed(
                title="🚨 NUEVO REPORTE",
                color=0xff0000,
                timestamp=datetime.now()
            )
            
            embed.add_field(name="👤 Usuario reportado", value=self.usuario, inline=False)
            embed.add_field(name="🎮 Nombre IC", value=self.nombre_ic, inline=False)
            embed.add_field(name="📝 Razón del reporte", value=self.razon, inline=False)
            
            if self.pruebas.value:
                embed.add_field(name="📎 Pruebas adjuntas", value=self.pruebas, inline=False)
            
            embed.add_field(name="🕐 Fecha del reporte", value=f"<t:{int(datetime.now().timestamp())}:F>", inline=False)
            embed.add_field(name="👮 Reportado por", value=f"{interaction.user.mention} ({interaction.user.id})", inline=False)
            
            embed.set_footer(text=f"ID del reporte: {interaction.id}")
            
            try:
                report_channel = bot.get_channel(REPORT_CHANNEL_ID)
                if report_channel:
                    await report_channel.send(embed=embed)
                    await interaction.response.send_message(
                        "✅ **Reporte enviado correctamente**\n"
                        "El equipo de administración revisará tu reporte pronto.",
                        ephemeral=True
                    )
                else:
                    await interaction.response.send_message(
                        "❌ Error: No se pudo encontrar el canal de reportes.",
                        ephemeral=True
                    )
            except Exception as e:
                await interaction.response.send_message(
                    f"❌ Error al enviar el reporte: {e}",
                    ephemeral=True
                )

    await interaction.response.send_modal(ReportModal())

# COMANDO CON PREFIJO !reportar
@bot.command()
async def reportar(ctx):
    embed = discord.Embed(
        title="🚨 SISTEMA DE REPORTES",
        description="Para reportar a un usuario, usa el comando `/reportar` (slash command) para obtener un formulario interactivo.\n\n"
                   "**O responde a este mensaje con la siguiente información:**\n"
                   "```\n"
                   "Usuario: @usuario o Usuario#1234\n"
                   "Nombre IC: Nombre en el juego\n"
                   "Razón: Descripción del reporte\n"
                   "Pruebas: Enlaces de imágenes/videos (opcional)\n"
                   "```",
        color=0xff0000
    )
    
    view = discord.ui.View()
    view.add_item(discord.ui.Button(
        label="📝 Usar /reportar (Recomendado)",
        style=discord.ButtonStyle.primary,
        custom_id="use_slash_report"
    ))
    
    await ctx.send(embed=embed, view=view)

# Manejar el botón del reporte
@bot.event
async def on_interaction(interaction: discord.Interaction):
    if interaction.type == discord.InteractionType.component:
        if interaction.data['custom_id'] == 'use_slash_report':
            await interaction.response.send_message(
                "💡 **Usa el comando slash:**\n"
                "Escribe `/reportar` en el chat para abrir el formulario de reporte interactivo.",
                ephemeral=True
            )

# COMANDOS DE FACCIONES CON ! (PREFIJO TRADICIONAL)

@bot.command()
async def pcn(ctx):
    embed = discord.Embed(title="🔴 PCN - Discord Oficial", color=0xff0000)
    embed.add_field(name="Enlace de invitación", value="https://discord.gg/29sABxKKzr", inline=False)
    view = discord.ui.View()
    view.add_item(discord.ui.Button(label="Unirse a PCN", url="https://discord.gg/29sABxKKzr", style=discord.ButtonStyle.link))
    await ctx.send(embed=embed, view=view)

@bot.command()
async def gob(ctx):
    embed = discord.Embed(title="🏛️ GOBIERNO - Discord Oficial", color=0x0000ff)
    embed.add_field(name="Enlace de invitación", value="https://discord.gg/66SCDxpcTE", inline=False)
    view = discord.ui.View()
    view.add_item(discord.ui.Button(label="Unirse al Gobierno", url="https://discord.gg/66SCDxpcTE", style=discord.ButtonStyle.link))
    await ctx.send(embed=embed, view=view)

@bot.command()
async def ejc(ctx):
    embed = discord.Embed(title="🎖️ EJÉRCITO - Discord Oficial", color=0x008000)
    embed.add_field(name="Enlace de invitación", value="https://discord.gg/Y2u6qXrrxg", inline=False)
    view = discord.ui.View()
    view.add_item(discord.ui.Button(label="Unirse al Ejército", url="https://discord.gg/Y2u6qXrrxg", style=discord.ButtonStyle.link))
    await ctx.send(embed=embed, view=view)

@bot.command()
async def bomb(ctx):
    embed = discord.Embed(title="🚒 BOMBEROS - Discord Oficial", color=0xff4500)
    embed.add_field(name="Enlace de invitación", value="https://discord.gg/G9ERHdHgv6", inline=False)
    view = discord.ui.View()
    view.add_item(discord.ui.Button(label="Unirse a Bomberos", url="https://discord.gg/G9ERHdHgv6", style=discord.ButtonStyle.link))
    await ctx.send(embed=embed, view=view)

@bot.command()
async def tst(ctx):
    embed = discord.Embed(title="🚦 TST - Discord Oficial", color=0xffff00)
    embed.add_field(name="Enlace de invitación", value="https://discord.gg/vXd6zjcQMJ", inline=False)
    view = discord.ui.View()
    view.add_item(discord.ui.Button(label="Unirse a Transito", url="https://discord.gg/vXd6zjcQMJ", style=discord.ButtonStyle.link))
    await ctx.send(embed=embed, view=view)

@bot.command()
async def eps(ctx):
    embed = discord.Embed(title="🏥 EPS - Discord Oficial", color=0xff69b4)
    embed.add_field(name="Enlace de invitación", value="https://discord.gg/W2prVrp2Ky", inline=False)
    view = discord.ui.View()
    view.add_item(discord.ui.Button(label="Unirse a EPS", url="https://discord.gg/W2prVrp2Ky", style=discord.ButtonStyle.link))
    await ctx.send(embed=embed, view=view)

@bot.command()
async def tele(ctx):
    embed = discord.Embed(title="🚡 Telepacifico - Discord Oficial", color=0x800080)
    embed.add_field(name="Enlace de invitación", value="https://discord.gg/SVNNBpMjKq", inline=False)
    view = discord.ui.View()
    view.add_item(discord.ui.Button(label="Unirse a Telepacifico", url="https://discord.gg/SVNNBpMjKq", style=discord.ButtonStyle.link))
    await ctx.send(embed=embed, view=view)

@bot.command()
async def banco(ctx):
    embed = discord.Embed(title="💰 Bancolombia - Discord Oficial", color=0xdaa520)
    embed.add_field(name="Enlace de invitación", value="https://discord.gg/fc5hZb2Ahz", inline=False)
    view = discord.ui.View()
    view.add_item(discord.ui.Button(label="Unirse a Bancolombia", url="https://discord.gg/fc5hZb2Ahz", style=discord.ButtonStyle.link))
    await ctx.send(embed=embed, view=view)

@bot.command()
async def facciones(ctx):
    embed = discord.Embed(
        title="🎯 TODAS LAS FACCIONES DISPONIBLES",
        description="Usa los comandos con **!** para obtener los enlaces:",
        color=0xffa500
    )
    
    facciones_lista = [
        ("🔴 Policia Nacional", "!pcn", "https://discord.gg/29sABxKKzr"),
        ("🏛️ Gobierno", "!gob", "https://discord.gg/66SCDxpcTE"),
        ("🎖️ Ejercito", "!ejc", "https://discord.gg/Y2u6qXrrxg"),
        ("🚒 Bomberos", "!bomb", "https://discord.gg/G9ERHdHgv6"),
        ("🚦 Transito", "!tst", "https://discord.gg/vXd6zjcQMJ"),
        ("🏥 EPS", "!eps", "https://discord.gg/W2prVrp2Ky"),
        ("🚡 Telepasifico", "!tele", "https://discord.gg/SVNNBpMjKq"),
        ("💰 Bancolombia", "!banco", "https://discord.gg/fc5hZb2Ahz")
    ]
    
    for nombre, comando, enlace in facciones_lista:
        embed.add_field(name=f"{nombre}", value=f"Comando: `{comando}`\n[Enlace directo]({enlace})", inline=True)
    
    await ctx.send(embed=embed)

@bot.command()
async def ayuda(ctx):
    embed = discord.Embed(
        title="🤖 CENTRO DE AYUDA - CalirpShop",
        description="**Lista de todos los comandos disponibles:**",
        color=0x0099ff
    )
    
    embed.add_field(name="🛒 **TIENDA (SLASH COMMAND)**", value="`/tienda` - Enlace a la tienda oficial CalirpShop", inline=False)
    embed.add_field(name="🚨 **REPORTES**", value="`/reportar` - Formulario interactivo para reportar usuarios\n`!reportar` - Instrucciones para reportar", inline=False)
    embed.add_field(name="🎯 **FACCIONES (COMANDOS CON !)**", value="`!pcn` - Discord de PCN\n`!gob` - Discord de Gobierno\n`!ejc` - Discord de Ejército\n`!bomb` - Discord de Bomberos\n`!tst` - Discord de Transito\n`!eps` - Discord de EPS\n`!tele` - Discord de Telefacifico\n`!banco` - Discord de Bancolombia", inline=False)
    embed.add_field(name="📋 **UTILIDADES**", value="`!facciones` - Ver todas las facciones\n`!ayuda` - Mostrar esta ayuda", inline=False)
    
    await ctx.send(embed=embed)

@bot.command()
async def test(ctx):
    await ctx.send("✅ ¡Bot funcionando correctamente!\n\n**Usa:**\n`/tienda` - Para la tienda\n`/reportar` - Para reportar usuarios\n`!ayuda` - Para ver todos los comandos")

@bot.command()
async def status(ctx):
    """Ver el estado del bot"""
    embed = discord.Embed(title="🤖 ESTADO DEL BOT", color=0x00ff00)
    embed.add_field(name="🌐 Hosting", value="Railway", inline=True)
    embed.add_field(name="📊 Servidores", value=len(bot.guilds), inline=True)
    embed.add_field(name="⏰ Uptime", value="24/7", inline=True)
    embed.add_field(name="🛠️ Desarrollador", value="Gost", inline=True)
    await ctx.send(embed=embed)

if __name__ == "__main__":
    print("🚀 Iniciando bot en Railway...")
    print("📋 Comandos disponibles:")
    print("   SLASH: /tienda, /reportar")
    print("   PREFIJO !: !pcn, !gob, !ejc, !bomb, !tst, !eps, !tele, !banco, !facciones, !ayuda, !reportar, !status")
    bot.run(TOKEN)
