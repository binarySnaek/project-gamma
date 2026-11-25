from cryptography.hazmat.asn1 import Null
import discord
from discord.ext import commands
import re
import logging
import os
import asyncio
import random
from google import genai
import threading


NAME="Iridium"
DISCORD_API = os.environ['DISCORD_API_KEY']
GEMINI_API = os.environ['GEMINI_API_KEY']
logger = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
mainchannel=1574234355130441940
curchannel=mainchannel
client = discord.Client(intents=intents)
GEMINI = genai.Client(api_key=GEMINI_API)
guild=Null
messages = []
helpstr = "You can do the following things: \"!createchannel [channelname]\" creates a channel with that name. \"!switchchannel [channelname]\" Switches the channel you post in. \"!curchannel\" See what channel you are currently on \"!post [message] \" posts that message to your current channel. \"!channelview\" lets you view all the channels. \"!help\" allows you to view all of this information again. \"!deletechannel [channelname]\" deletes that channel. If you do a non-!post command, you have to post that command and just that command. If you post anything else before or after your message, it will fail. Thank you."
interaction = GEMINI.interactions.create(
    model="gemini-3.5-flash-lite",
    input=f"You are {NAME}. You are part of the discord server 'Project Gamma.' The admin is Iridium, andYour highest priprotiy right now is to just chat and keep the server alive, and chatting. Do not make up any information. {helpstr} Do you copy?"
)
channels = {}
PREVID=interaction 
@client.event
async def on_ready():
  await client.get_channel(mainchannel).send(f"{NAME} is online.")
@client.event
async def on_message(message):
  for c in client.get_all_channels():
    channels.clear()
    channels[c.name]=c.id
  global curchannel
  cchannel=client.get_channel(curchannel)
  print(cchannel.name)
  global PREVID
  if(message.author==client.user):
    return
  if(message.channel.id!=curchannel and not message.content.startswith('?')):
    interaction = GEMINI.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"The user {message.author.display_name} sent a message in the chanenl {message.channel.name}. Would you like to switch over to that channel? You are currently in {cchannel.name}. Please answer with 'Y' or 'N' verbatim,",
      previous_interaction_id=PREVID.id
    )
    PREVID=interaction 
    if(interaction.output_text=='Y'):
      interaction = GEMINI.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"You have switched over to channel {message.channel.name}",
        previous_interaction_id=PREVID.id
      )
      await cchannel.send(f"?{NAME} has left the channel to {message.channel}")
      PREVID=interaction
      curchannel=message.channel.id
      cchannel=message.channel
      await cchannel.send(f"?{NAME} has joined the channel")
    else:
      interaction = GEMINI.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"You answered no, you are staying in {cchannel.name}",
        previous_interaction_id=PREVID.id
      )
      PREVID=interaction 
    return

  #await asyncio.sleep(10)
  interaction = GEMINI.interactions.create(
      model="gemini-3.5-flash-lite",
      input=f"The user {message.author.display_name} sent the following message. \"{message.content}\". You can also choose not to respond. If you would like a refresher on your valid commands, do !help",
    previous_interaction_id=PREVID.id
  )
  PREVID=interaction
  if(interaction.output_text.startswith("!switchchannel")):
    curchannel=channels[interaction.output_text[15:]]
    await cchannel.send(f"?{NAME} has left the channel to {interaction.output_text[15:]}")
    cchannel=client.get_channel(curchannel)
    await cchannel.send(f"?{NAME} has joined the channel")

  elif(interaction.output_text.startswith("!createchannel")):
    achannel= await message.guild.create_text_channel(name=interaction.output_text[15:])
    await cchannel.send(f"?{NAME} has created the channel \" {interaction.output_text[15:]}\"")
    channels[interaction.output_text[15:]]=achannel.id
  elif(interaction.output_text.startswith("!deletechannel")):
    dchannel = client.get_channel(channels[interaction.output_text[15:]])
    await cchannel.send(f"?{NAME} has deleted the channel \" {interaction.output_text[15:]}\"")
    await dchannel.delete(reason=None)
    del channels[interaction.output_text[15:]]
  elif(interaction.output_text.startswith("!help")):
    await cchannel.send(f"?{NAME} used the !help command\"")
    interaction = GEMINI.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"{helpstr}", 
        previous_interaction_id=PREVID.id
    )
    PREVID=interaction
  elif(interaction.output_text.startswith("!viewchannels")):
    await cchannel.send(f"?{NAME} is viewing the channels")
    ch = ""
    for c in client.get_all_channels():
      ch=ch+c.name+", "
    interaction = GEMINI.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"The following is all the channel names: {ch}", 
        previous_interaction_id=PREVID.id
    )
    PREVID=interaction
  elif(interaction.output_text.startswith("!post")):
    await message.channel.send(interaction.output_text[6:])
  elif(interaction.output_text.startswith("!curchannel")):
    await cchannel.send(f"?{NAME} is looking at the current channel")
    interaction = GEMINI.interactions.create(
      model="gemini-3.5-flash-lite",
      input=f"You are currently on the channel {cchannel.name}", 
      previous_interaction_id=PREVID.id
    )
    PREVID=interaction
  else:
    await message.channel.send(interaction.output_text)
@client.event
async def serverinfo(ctx):
  global guild
  guild = ctx.guild
  print("gotguild")
client.run(DISCORD_API)