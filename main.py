import discord
from discord.ext import commands
import logging
import os
import asyncio
import random
from google import genai
DISCORD_API = os.environ['DISCORD_API_KEY']
GEMINI_API = os.environ['GEMINI_API_KEY']
logger = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents= discord.Intents.default();
intents.message_content = True
intents.members = True

client = discord.Client(intents=intents)
PREVID = -1
GEMINI = genai.Client(api_key=GEMINI_API)
@client.event
async def on_ready():
  print("Iridium is online.")
@client.event
async def on_message(message):
  print(message.content)
  #await asyncio.sleep(random.randint(10, 20)) 
  interaction = GEMINI.interactions.create(
      model="gemini-3.8-flash",
      input=f"You are Iridium, administrator of the server 'Project Gamma.' The server owner is Amethyst, and your moderator will be Permafrost. The user {message.author} sent the following message. \"{message.content}\". Generarate a response."
  )
  print(interaction.output_text)
  await message.channel.send(interaction.output_text)
  
client.run(DISCORD_API)