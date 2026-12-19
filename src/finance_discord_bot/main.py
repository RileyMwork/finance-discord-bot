# This example requires the 'message_content' intent.

import os

import discord
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready() -> None:
    print(f"We have logged in as {client.user}")


@client.event
async def on_message(message: discord.Message) -> None:
    if message.author == client.user:
        return

    print(f"Received message: {message.content}")

    for member in message.mentions:
        if member.name == "finance-bot":
            if "hello" in message.content.lower():
                await message.channel.send(f"Hello! I'm finance-bot.")

    

client.run(os.environ["DISCORD_BOT_TOKEN"])
