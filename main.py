import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from config import BOT_TOKEN
from services import convert_currency

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "👋 Привет! Я финтех-бот для работы с курсами валют.\n\n"
        "Чтобы перевести валюту, отправь команду вида:\n"
        "`/convert 100 USD EUR`",
        parse_mode="Markdown",
    )


@dp.message(Command("convert"))
async def convert_handler(message: types.Message):
    args = message.text.split()

    if len(args) != 4:
        await message.answer(
            "⚠️ Неверный формат команды!\n"
            "Пример использования: `/convert 100 USD EUR`",
            parse_mode="Markdown",
        )
        return

    try:
        amount = float(args[1])
        base_curr = args[2]
        target_curr = args[3]
    except ValueError:
        await message.answer("⚠️ Сумма должна быть числом!")
        return

    result = convert_currency(amount, base_curr, target_curr)

    if result is not None:
        await message.answer(
            f"💵 *{amount} {base_curr.upper()}* = *{result:.2f} {target_curr.upper()}*",
            parse_mode="Markdown",
        )
    else:
        await message.answer(
            "❌ Не удалось получить курс. Проверь правильность названия валют."
        )


async def main():
    print("🚀 Бот запущен...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())