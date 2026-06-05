import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

# NOVA FUNÇÃO
@bot.command()
async def soma(ctx, a: int, b: int):
    resultado = a + b
    await ctx.send(f"A soma de {a} + {b} é {resultado}!")

bot.run("MTUxMDAxNzU4OTIyNzU1Njg3NA.GXk9OS.PcBX9-5r4sTqDTN2JPbMpiot9OOw5VoHeLFzYM")

