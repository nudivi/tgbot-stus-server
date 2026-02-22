import asyncio
import os
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
import config

logging.basicConfig(level=logging.INFO)
bot = Bot(token=config.TOKEN)
dp = Dispatcher()

# Клавиатура
main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📊 Статус"), KeyboardButton(text="🐳 Docker")],
        [KeyboardButton(text="💾 Диск"), KeyboardButton(text="🌐 Сеть")],
        [KeyboardButton(text="🔄 Рестарт Zapret"), KeyboardButton(text="⚠️ REBOOT")]
    ],
    resize_keyboard=True
)

def run_cmd(cmd):
    return os.popen(cmd).read().strip()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    if message.from_user.id == config.ADMIN_ID:
        await message.answer("🛠 Система управления сервером активна.", reply_markup=main_kb)
    else:
        await message.answer("🔒 Доступ ограничен.")

@dp.message(F.text == "📊 Статус")
async def get_status(message: types.Message):
    if message.from_user.id == config.ADMIN_ID:
        cpu = run_cmd("top -bn1 | grep 'Cpu(s)' | awk '{print $2}'")
        ram = run_cmd("free -m | awk 'NR==2{printf \"%.2f%%\", $3*100/$2 }'")
        await message.answer(f"🖥 **Server Status**\nCPU: {cpu}%\nRAM: {ram}", parse_mode="Markdown")

@dp.message(F.text == "🐳 Docker")
async def get_docker(message: types.Message):
    if message.from_user.id == config.ADMIN_ID:
        res = run_cmd('docker ps --format "{{.Names}}: {{.Status}}"')
        await message.answer(f"📦 **Containers:**\n{res if res else 'No active containers'}")

@dp.message(F.text == "💾 Диск")
async def get_disk(message: types.Message):
    if message.from_user.id == config.ADMIN_ID:
        res = run_cmd("df -h / | awk 'NR==2{print $4}'")
        await message.answer(f"💾 Свободно на диске: {res}")

@dp.message(F.text == "🌐 Сеть")
async def get_net(message: types.Message):
    if message.from_user.id == config.ADMIN_ID:
        ip = run_cmd("curl -s ifconfig.me")
        await message.answer(f"🌍 Внешний IP: `{ip}`", parse_mode="Markdown")

@dp.message(F.text == "🔄 Рестарт Zapret")
async def restart_z(message: types.Message):
    if message.from_user.id == config.ADMIN_ID:
        os.system("sudo systemctl restart zapret")
        await message.answer("✅ Zapret перезапущен")

@dp.message(F.text == "⚠️ REBOOT")
async def reboot(message: types.Message):
    if message.from_user.id == config.ADMIN_ID:
        await message.answer("🚀 Перезагрузка через 5 секунд...")
        await asyncio.sleep(5)
        os.system("sudo reboot")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())