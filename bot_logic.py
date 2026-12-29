
import discord
import os
from bot_logic import gen_pass, gen_emoji, virar_moeda

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f'Fizemos login como {client.user}')


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send("Hello!")

    elif message.content.startswith('$bye'):
        await message.channel.send("👋")

    elif message.content.startswith('$emoji'):
        await message.channel.send(gen_emoji())

    elif message.content.startswith('$moeda'):
        await message.channel.send(virar_moeda())

    elif message.content.startswith('$senha'):
        await message.channel.send(gen_pass(10))

    elif message.content.startswith('$ajuda'):
        mensagem = """
📚 CENTRAL DE AJUDA DO BOT

$hello - Cumprimenta o usuário.
$bye - Envia uma despedida.
$emoji - Gera um emoji aleatório.
$moeda - Joga cara ou coroa.
$senha - Gera uma senha aleatória.
$ajuda - Mostra todos os comandos.

Digite um comando para começar!
"""
        await message.channel.send(mensagem)


client.run(os.getenv("DISCORD_TOKEN"))
