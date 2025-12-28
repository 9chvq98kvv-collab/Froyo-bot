import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

FROYO_IMAGES = [
    "https://images.unsplash.com/photo-1505250469679-203ad9ced0cb",
    "https://images.unsplash.com/photo-1497051788611-2c64812349fa",
    "https://images.unsplash.com/photo-1464979681340-bdd28a61699e",
    "https://images.unsplash.com/photo-1551024601-bec78aea704b",
    "https://images.unsplash.com/photo-1563805042-7684c019e1cb",
    "https://images.unsplash.com/photo-1542444459-db47fbc1c9b7",
    "https://images.unsplash.com/photo-1578985545062-69928b1d9587",
    "https://images.unsplash.com/photo-1589712235274-72f4b6b6c9c2",
]

@bot.event
async def on_ready():
    print(f"🍦 Froyo is online as {bot.user}")

@bot.command()
async def froyo(ctx):
    for img in random.sample(FROYO_IMAGES, 5):
        await ctx.send(img)

bot.run(os.getenv("TOKEN"))
