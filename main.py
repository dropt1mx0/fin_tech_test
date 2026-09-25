import asyncio
import os
from aiohttp import web
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from config import BOT_TOKEN
from services import convert_currency, get_popular_rates

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Обработчик для Render, чтобы он видел открытый веб-порт
async def handle_ping(request):
    return web.Response(text="Bot is running!")


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "👋 Привет! Я финтех-бот для работы с курсами валют.\n\n"
        "Чтобы перевести валюту, отправь команду вида:\n"
        "/convert 100 USD EUR\n\n"
        "Или посмотри основные курсы: /rates"
    )


@dp.message(Command("convert"))
async def convert_handler(message: types.Message):
    args = message.text.split()

    if len(args) != 4:
        await message.answer("⚠️ Неверный формат! Используй: /convert 100 USD EUR")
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
            "❌ Не удалось получить курс. Проверь названия валют."
        )


@dp.message(Command("rates"))
async def rates_handler(message: types.Message):
    rates = get_popular_rates("USD")

    if rates:
        text = "📊 *Актуальные курсы к 1 USD:*\n\n"
        for currency, rate in rates.items():
            text += f"• *{currency}*: {rate:.2f}\n"
        await message.answer(text, parse_mode="Markdown")
    else:
        await message.answer("❌ Не удалось загрузить курсы валют.")


async def main():
    # Запускаем лёгкий веб-сервер на порту, предоставленном Render
    app = web.Application()
    app.router.add_get("/", handle_ping)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

    print("🚀 Бот и веб-сервер запущены...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())