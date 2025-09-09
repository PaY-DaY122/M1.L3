import discord
from discord.ext import commands
import random

# Introducción en cada archivo del bot de Discord
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# Bot con el comando prefix
bot = commands.Bot(command_prefix="!", intents=intents)

# Funciones para el bot de Discord
def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password

def gen_emoji():
    emojis = ["\U0001f600", "\U0001f642", "\U0001F606", "\U0001F923"]
    return random.choice(emojis)

def flip_coin():
    flip = random.randint(0, 1)
    return "CARA" if flip == 0 else "CRUZ"

# Eventos del bot de Discord
@bot.event
async def on_ready():
    print(f'Sesión iniciada como {bot.user}')

@bot.event
async def on_message(message):
    # Evita que el bot se responda a sí mismo
    if message.author == bot.user:
        return

    # Respuesta a mensajes normales (con prefijo)
    if message.content.lower() == "hola":
        await message.channel.send("¡Hola! 😄")
    elif message.content.lower() == "chau":
        await message.channel.send("¡Adiós, cuídate! 👋")
    elif message.content.lower() == "gracias":
        await message.channel.send("De nada! 😊")

    # Importante: dejar que el sistema de comandos siga funcionando
    await bot.process_commands(message)

# Comandos del bot de Discord
@bot.command()
async def hello(ctx):
    await ctx.send("¡Hola! Soy un bot")

@bot.command()
async def smile(ctx):
    await ctx.send(gen_emoji())

@bot.command()
async def coin(ctx):
    await ctx.send(flip_coin())

@bot.command()
async def password(ctx, length: int = 15):
    await ctx.send(gen_pass(length))

@bot.command()
async def calc(ctx, operador: str, num1: float, num2: float):
    if operador == "suma":
        resultado = num1 + num2
    elif operador == "resta":
        resultado = num1 - num2
    elif operador == "mult":
        resultado = num1 * num2
    elif operador == "div":
        if num2 == 0:
            await ctx.send("¡¡Error!! No se puede dividir por cero.")
            return
        resultado = num1 / num2
    else:
        await ctx.send("Operador no válido. Usa: suma, resta, mult, div.")
        return
    
    await ctx.send(f"Su resultado es: {resultado}")

bot.run("TU TOKEN VA AQUÍ")
