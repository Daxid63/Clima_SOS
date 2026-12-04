# Importa as bibliotecas necessárias
import asyncio
import random  # Biblioteca para gerar números aleatórios
from urllib.parse import quote

# Se necessário, reinicia o bot usando o Python 3.12 instalado no Windows.
import discord  # Biblioteca para trabalhar com a API do Discord
from discord.ext import commands  # Módulo para criação de comandos do bot


import pyttsx3  # Biblioteca para síntese de fala
import requests  # Biblioteca para realizar requisições HTTP

# Inicializa o sintetizador de voz
engine = pyttsx3.init()  # Cria um objeto para síntese de fala

# Inicializa o objeto do bot
intents = discord.Intents.default()  # Configura as permissões do bot
intents.message_content = True
# Permite que o bot leia o conteúdo das mensagens.
bot = commands.Bot(
    command_prefix="!",
    intents=intents,
)  # Cria o bot com o prefixo especificado


# Função para obter a previsão do tempo usando a API wttr.in
def get_weather(city: str) -> str:
    """Obtém informações meteorológicas para a cidade especificada.

    Parâmetros:
        city (str): Nome da cidade

    Retorna:
        str: Informações meteorológicas ou uma mensagem de erro
    """
    base_url = f"https://wttr.in/{quote(city)}?format=%C+%t"
    try:
        response = requests.get(base_url, timeout=10)
        response.raise_for_status()
        return response.text.strip()
    except requests.RequestException:
        pass
    return (
        "Não foi possível obter os dados meteorológicos. "
        "Tente novamente mais tarde."
    )


# Função para síntese de fala
def speak(text: str):
    """Converte o texto fornecido em fala usando a biblioteca pyttsx3.

    Parâmetros:
        text (str): Texto que será reproduzido por voz
    """
    engine.say(text)
    engine.runAndWait()


# Comando para obter a previsão do tempo
@bot.command()
async def weather(ctx, *, city: str):
    """Obtém informações meteorológicas e as reproduz em voz."""
    weather_info = await asyncio.to_thread(get_weather, city)
    await ctx.send(f"Tempo em {city}: {weather_info}")
    # speak(weather_info)  # Removido para evitar reprodução local de áudio no servidor


@bot.command()
async def global_advice(ctx):
    advice_list = [
        (
            "Caminhe, pedale ou use transporte público e caronas para reduzir "
            "a queima de combustíveis fósseis. Prefira trens ou encontros "
            "virtuais em vez de viagens aéreas frequentes."
        ),
        (
            "Use lâmpadas de LED e eletrodomésticos eficientes (como os com "
            "Selo Procel). Modere no ar-condicionado e no aquecedor, e sempre "
            "que possível opte por fontes renováveis, como energia solar."
        ),
        (
            "Aumente o consumo de vegetais e reduza o de carne bovina e "
            "laticínios, que geram mais emissões. Compre de produtores "
            "locais, "
            "evite o desperdício de comida e faça compostagem de restos "
            "orgânicos para reduzir a emissão de metano em aterros."
        ),
        (
            "Compre apenas o necessário, conserte objetos em vez de descartar "
            "e separe o lixo para reciclagem."
        ),
        "Alimente-se de forma equilibrada.",
        (
            "Apoiar políticas climáticas, exigir fiscalização ambiental e "
            "cobrar metas de redução de emissões de governos e empresas."
        ),
        (
            "Combater o desmatamento, restaurar áreas degradadas e adotar "
            "práticas agrícolas de baixo carbono"
        ),
        (
            "É preciso começar a utilizar energias renováveis para reduzir "
            "a dependência de combustíveis fósseis"
        ),
    ]
    advice = random.choice(advice_list)
    await ctx.send(advice)
    speak(advice)


@bot.command()
async def calculator(ctx, digit1: float, operator: str, digit2: float):
    """Realiza operações matemáticas básicas."""
    if operator == "+":
        result = digit1 + digit2
    elif operator == "-":
        result = digit1 - digit2
    elif operator == "*":
        result = digit1 * digit2
    elif operator == "/":
        if digit2 != 0:
            result = digit1 / digit2
        else:
            await ctx.send("Erro: Divisão por zero não é permitida.")
            return
    else:
        await ctx.send("Erro: Operador inválido. Use +, -, * ou /.")
        return

    message = (
        f"O resultado de {digit1} {operator} {digit2} "
        f"é {result}."
    )
    await ctx.send(message)
    speak(message)


@bot.command()
async def dice(ctx, lados: int):
    """Sorteia um número para um dado com a quantidade de lados informada."""
    if lados < 2:
        await ctx.send("Erro: O dado precisa ter pelo menos 2 lados.")
        return

    resultado = random.randint(1, lados)
    message = f"Você lançou um dado de {lados} lados e tirou {resultado}!"
    await ctx.send(message)
    speak(message)


# Inicia o bot usando o token definido na variável de ambiente DISCORD_TOKEN.
bot.run()
