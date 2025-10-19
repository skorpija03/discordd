import discord
from discord.ext import commands
import requests
from keep_alive import keep_alive
import os

keep_alive()

TOKEN = os.environ.get("DISCORD_TOKEN")
SERVER_ID = os.environ.get("SERVER_ID")
WEBHOOK_URL = os.environ.get("WEBHOOK_URL")

if not TOKEN:
    print("ERROR: DISCORD_TOKEN environment variable is not set!")
    exit(1)

if not SERVER_ID:
    print("ERROR: SERVER_ID environment variable is not set!")
    exit(1)
    
if not WEBHOOK_URL:
    print("ERROR: WEBHOOK_URL environment variable is not set!")
    exit(1)

SERVER_ID = int(SERVER_ID)

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot je prijavljen kao {bot.user}")
    print(f"Praćenje servera: {SERVER_ID}")
    print("Bot je spreman za rad!")

@bot.event
async def on_member_remove(member):
    if member.guild.id == SERVER_ID:
        message = f"💔 {member.name}#{member.discriminator} je napustio Nova Kuca Online Gaming Community discord server!"
        
        try:
            response = requests.post(WEBHOOK_URL, json={"content": message})
            if response.status_code == 204:
                print(f"Webhook poslat: {member.name} je napustio server")
            else:
                print(f"Greška pri slanju webhook-a: {response.status_code}")
        except Exception as e:
            print(f"Greška pri slanju webhook-a: {e}")

bot.run(TOKEN)
