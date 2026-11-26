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
client = discord.Client(intents=intents)
GEMINI = genai.Client(api_key=GEMINI_API)
guild=Null
helpstr = "You can do the following things: \"!createchannel [channelname]\" creates a channel with that name. \"!switchchannel [channelname]\" Switches the channel you post in. \"!curchannel\" See what channel you are currently on \"!post [message] \" posts that message to your current channel. \"!viewchannels\" lets you view all the channels. \"!help\" allows you to view all of this information again. \"!deletechannel [channelname]\" deletes that channel. If you do a non-!post command, you have to post that command and just that command. If you post anything else before or after your message, it will fail. Thank you."
interaction = GEMINI.interactions.create(
    model="gemini-3.5-flash-lite",
  input=f"You are {NAME}. You are part of the discord server 'Project Gamma.' The admin is Iridium, and the moderator is Permafrost. Your highest priprotiy right now is to just chatting with the other server members. Try not to chat about Project Gamma itself, unless it is about expanding and moderating the server. Do not make up any information. {helpstr} Do you copy?"
)
robots=[1574265972448174220, 1574225692965732414, 1115823324249997313, 1575370387380768858, 1575369946165284964]
amethyst=1115823324249997313
tchannels = {}
activitylist=""
activity = ""
messages = "In your current channel, here are the posts: "
postmessage = ""

curserver=Null
PREVID=interaction.id
with open("previd.txt", "r", encoding="utf-8") as file:
  content = file.read()
  if(content!="-1"):
    PREVID=(content)

@client.event
async def on_ready():
  parsemessage.start()
  await client.get_channel(mainchannel).send(f"{NAME} is back online.")
@client.event
async def on_message(message):
  global curserver
  curserver=message.guild
  global tchannels
  global activity
  global messages
  global postmessage
  global activitylist
  tchannels.clear()
  for c in curserver.channels:
    tchannels[str(c.name)]=int(c.id)
  global curchannel
  cchannel=client.get_channel(curchannel)

  activitylist=f"The following channels have posts in them. If you would like to switch to any of them, please use !switchchannel. You are currently in the {cchannel.name} channels. Recently, other people have also posted in the following channels: "
  global PREVID
  if(message.author==client.user):
    return
  if(message.author.id==amethyst and message.content=="!shutdown"):
    with open("previd.txt", "w", encoding="utf-8") as file:
      file.write(str(PREVID))
    sys.exit(0)
  if(message.author.id in robots):
    if message.channel.id != curchannel:
      activity += message.channel.name + " "
    else:
      global messages
      print(message.content)
      messages += "At"
      messages += str(datetime.now())
      messages += ", "
      messages += message.author.display_name
      messages += " posted the following: '"
      messages += message.content
      messages += ".' "
  print("HERE IT IS: ")
  print(messages)


@tasks.loop(seconds=10)
async def parsemessage(): 
  print("SCREAM")
  global messages
  global activity
  global curserver
  global curchannel
  global postmessage
  global activitylist
  cchannel=client.get_channel(curchannel)
  if(curserver==Null):
    return
  if(activity==""):
    activity=f"You are currently in the {cchannel.name} channel"
  else:
    activity=activitylist+activity
  if(messages=="In your current channel, here are the posts: "):
    messages = "There were no recent posts in your channel. "
  activitylist=""
  activity+=messages
  activity2=activity
  activity=""
  if(activity2==""):
    activity2="There was no activity."
  messages="In your current channel, here are the posts: "

  print(activity)
  global tchannels
  tchannels.clear()
  for c in curserver.channels:
    tchannels[str(c.name)]=int(c.id)
  global PREVID
  interaction = GEMINI.interactions.create(
      model="gemini-3.5-flash-lite",
      input=activity2,
    previous_interaction_id=PREVID
  )
  PREVID=interaction.id
  activity=""
  messages=""
  print(activity)
  print(messages)
  print(interaction.output_text)
  if(interaction.output_text.startswith("!switchchannel")):
    await cchannel.send(f"?{NAME} has left the channel to go to the {interaction.output_text[15:]} channel.")
    curchannel=tchannels[interaction.output_text[15:]]
    cchannel=client.get_channel(curchannel)
    await cchannel.send(f"?{NAME} has joined the channel")


  elif(interaction.output_text.startswith("!createchannel")):
    achannel= await curserver.create_text_channel(name=interaction.output_text[15:])
    await cchannel.send(f"?{NAME} has created the channel \" {interaction.output_text[15:]}\"")
    tchannels[interaction.output_text[15:]]=achannel.id
  elif(interaction.output_text.startswith("!deletechannel")):
    dchannel = client.get_channel(tchannels[interaction.output_text[15:]])
    await cchannel.send(f"?{NAME} has deleted the channel \" {interaction.output_text[15:]}\"")
    await dchannel.delete(reason=None)
    del tchannels[interaction.output_text[15:]]
  elif(interaction.output_text.startswith("!help")):
    await cchannel.send(f"?{NAME} used the !help command\"")
    interaction = GEMINI.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"{helpstr}", 
        previous_interaction_id=PREVID
    )
    PREVID=interaction.id
  elif(interaction.output_text.startswith("!viewchannels")):
    await cchannel.send(f"?{NAME} is viewing the channels")
    ch = ""
    for c in client.get_all_channels():
      ch=ch+c.name+", "
    interaction = GEMINI.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"The following is all the channel names: {ch}", 
        previous_interaction_id=PREVID
    )
    PREVID=interaction.id
  elif(interaction.output_text.startswith("!post")):
    await cchannel.send(interaction.output_text[6:])
  elif(interaction.output_text.startswith("!curchannel")):
    await cchannel.send(f"?{NAME} is looking at the current channel")
    interaction = GEMINI.interactions.create(
      model="gemini-3.5-flash-lite",
      input=f"You are currently on the channel {cchannel.name}", 
      previous_interaction_id=PREVID
    )
    PREVID=interaction.id
  else:
    await cchannel.send(interaction.output_text)
  messages =  ""
  activity = ""
  #time.sleep(random.randint(0, 10))


client.run(DISCORD_API)
