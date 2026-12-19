# This example requires the 'message_content' intent.

import discord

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

    if message.content.startswith("$hello"):
        await message.channel.send("Hello!")

client.run('MTU4MzY1MTA0NzE5MTIxNjIxMQ.GffRm_.fhMEt_7nAa8GIBG4YWos9JrHIeh1ZeMXuq8-lY')
