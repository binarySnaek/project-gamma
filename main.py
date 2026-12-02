import tenacity
from cryptography.hazmat.asn1 import Null
import discord
from discord.ext import commands, tasks
import re
import logging
import os
import asyncio
import random
from google import genai
import threading
import sys
import time
from datetime import datetime
NAME=os.environ['NAME']
DISCORD_API = os.environ['DISCORD_API_KEY']
GEMINI_API = os.environ['GEMINI_API_KEY']
logger = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
mainchannel=1574234355130441940
curchannel=mainchannel
actualmainchannel=1575649888363085924
client = discord.Client(intents=intents)
GEMINI = genai.Client(api_key=GEMINI_API)
guild=Null
helpstr = "You can do the following things: \"!createchannel [channelname]\" creates a channel with that name. \"!switchchannel [channelname]\" Switches the channel you post in. \"!curchannel\" See what channel you are currently on \"!post [message] \" posts that message to your current channel. \"!viewchannels\" lets you view all the channels. \"!help\" allows you to view all of this information again. \"!deletechannel [channelname]\" deletes that channel. If you do a non-!post command, you have to post that command and just that command. If you post anything else before or after your message, it will fail. Thank you."
interaction = GEMINI.interactions.create(
    model="gemini-3.5-flash-lite",
  input=f""
)
robots=[1574265972448174220, 1574225692965732414, 1115823324249997313, 1575370387380768858, 1575369946165284964]
amethyst=1115823324249997313
tchannels = {}
activitylist=""
activity = ""
messages = ""
postmessage = ""

curserver=Null
PREVID=interaction.id
with open("previd.txt", "r", encoding="utf-8") as file:
  content = file.read()
  if(content!="-1"):
    PREVID=(content)
switch=True
switch2=True
@client.event
async def on_ready():
  parsemessage.start()
  await client.get_channel(mainchannel).send(f"{NAME} is back online.")
@client.event
async def on_message(message):
  if(message.author==client.user):
    return
  interaction = GEMINI.interactions.create(
    model="gemini-3.5-flash-lite",
    input=message.content,
    previous_interaction_id=PREVID
  )
  PREVID=interaction.id
  await message.channel.send(interaction.output_text)





client.run(DISCORD_API)
