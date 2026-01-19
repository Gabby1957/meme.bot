import discord
import random
import asyncio
import aiohttp

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

async def get_dog_image_url():
    url = "https://random.dog/woof.json"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as res:
            data = await res.json()
            return data["url"]

# Meme categories (add your own URLs!)
memes = {
    "animals": [
        "https://us-tuna-sounds-images.voicemod.net/86ff584f-468c-4cbf-a681-8c1eb58c4957-1672013490524.jpg",
        "https://www.rd.com/wp-content/uploads/2020/12/Koala-new.jpg"
    ],
    "gaming": [
        "https://www.reddit.com/media?url=https%3A%2F%2Fpreview.redd.it%2F90s97aifzwe81.jpg%3Fwidth%3D640%26crop%3Dsmart%26auto%3Dwebp%26s%3Dffb57cdbf187cfceff94a3b3abebfa85839bd559",
        "https://static1.thegamerimages.com/wordpress/wp-content/uploads/2017/09/YOLO-meme-Call-of-Duty.jpg"
    ],
    "random": [
        "https://sayingimages.com/wp-content/uploads/classwork-funny-math-memes.jpg",
        ""
    ]
}

def get_random_meme():
    category = random.choice(list(memes.keys()))
    return random.choice(memes[category])

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    content = message.content.lower()

    # $help
    if content.startswith('$help'):
        help_text = (
            "**Available Commands:**\n"
            "`$hello` - Bot says hello.\n"
            "`$bye` - Bot says bye.\n"
            "`$guess` - Play a number guessing game.\n"
            "`$joke` - Get a random joke.\n"
            "`$fact` - Get a random fun fact.\n"
            "`$number` - Get a random number between 1 and 100.\n"
            "`$dog` - Sends a random dog picture.\n"
            "`$meme` - Sends a random meme.\n"
        )
        await message.channel.send(help_text)

    # $hello
    elif content.startswith('$hello'):
        await message.channel.send("Hello!")

    # $bye
    elif content.startswith('$bye'):
        await message.channel.send("bye!")

    # $guess
    elif content.startswith('$guess'):
        await message.channel.send("Guess a number between 1 and 10.")

        def check(m):
            return (
                m.author == message.author and
                m.channel == message.channel and
                m.content.isdigit()
            )

        answer = random.randint(1, 10)

        try:
            guess = await client.wait_for(
                'message',
                check=check,
                timeout=5.0
            )
        except asyncio.TimeoutError:
            await message.channel.send(f"Too slow! The number was {answer}.")
            return

        if int(guess.content) == answer:
            await message.channel.send("Correct!")
        else:
            await message.channel.send(f"Wrong! The number was {answer}.")

    # $joke
    elif content.startswith('$joke'):
        jokes = [
            "Why did the scarecrow win an award? Because he was outstanding in his field.",
            "I tried to catch fog yesterday. Mist.",
            "Why don’t eggs tell jokes? They’d crack each other up."
        ]
        await message.channel.send(random.choice(jokes))

    # $fact
    elif content.startswith('$fact'):
        facts = [
            "Honey never spoils.",
            "Octopuses have three hearts.",
            "A group of flamingos is called a 'flamboyance'."
        ]
        await message.channel.send(random.choice(facts))

    # $number
    elif content.startswith('$number'):
        num = random.randint(1, 100)
        await message.channel.send(f"Your random number is {num}.")

    # $dog
    elif content.startswith('$dog'):
        try:
            url = await get_dog_image_url()
            await message.channel.send(url)
        except:
            await message.channel.send("Couldn't fetch a dog right now.")

    # $meme
    elif content.startswith('$meme'):
        meme_url = get_random_meme()
        await message.channel.send(meme_url)

# Add your token here
client.run("")
