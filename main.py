import os

import wikipedia
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv
from mistralai import Mistral

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
wikipedia.set_lang("uz")
dp = Dispatcher()

# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Assalomu alaykum {message.from_user.full_name} Sizga qanday yordam bera olaman")

@dp.message()
async def wiki(msg:Message):
    matn=(wikipedia.summary(msg.text))
    await msg.answer(matn)

@dp.message()
async def gpt(msg:Message):
    try:
        with Mistral(
            api_key="ag_019c60753805701e9498ef66c3035a33",
        ) as mistral:

            res = mistral.chat.complete(model="mistral-small-latest", messages=[
                {
                    "content": f"{msg.text}",
                    "role": "user",
                },
        ], stream=False)

            # Handle response
            await msg.answer(res.choices[0].mwssage.content)
    except:
        await msg.answer("Xatolik javob ola olmadim")



# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    print("BOT Muvafaqatli otdi👍")
    await dp.start_polling(bot)
