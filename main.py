import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
print('hello')

TOKEN = "8951349701:AAFn3fYkzXEjprhViCEWFyYbpAjqaG_Lzos"

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        f"Salom, {message.from_user.full_name}! 👋\n"
        "Botimizga xush kelibsiz!"
    )


@dp.message()
async def message_handler(message: Message):
    await message.answer(
        f"Siz yozdingiz: {message.text}"
    )


async def main():
    print("Bot ishga tushdi...")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())