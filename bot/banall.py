import discord
import os
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN_DC")

bot = commands.Bot(command_prefix=".", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print(f"{bot.user} on — diga .ban em chat")

@bot.command(name="ban")
async def ban(ctx):
    guild = ctx.guild
    if not guild:
        return
    # Bane um por um
    for m in guild.members:
        if m.id != bot.user.id:          # não bane a si mesmo
            try:
                await guild.ban(m, reason=".")
                print("Banido:", m)
            except:
                pass
    await ctx.send("Todos banidos.")
    await bot.close()

def acc():
    bot.run(TOKEN)

if __name__ == "__main__":
    acc()
