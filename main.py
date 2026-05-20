import discord
from discord.ext import commands
import random
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)
dicas = ["não jogue o lixo na rua pois isso pode afetar o mundo e os animais, jogue o lixo no lixo!", "um simples papel jogado no chão pode viajar até rios e mares, use a lixeira.", "recicle o lixo para ajudar a preservar o meio ambiente e reduzir a quantidade de lixo que vai para os aterros sanitários!", "composte o lixo orgânico para criar um adubo natural e reduzir a quantidade de lixo que vai para os aterros"]
@bot.event
async def on_ready():
    print(f"bot conectado como{bot.user.name} ({bot.user.id})")
@bot.command()
async def lixo(ctx):
    await ctx.send(random.choice(dicas))

bot.run("")
