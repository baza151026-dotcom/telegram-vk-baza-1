import sys
import os
# Добавляем папку с библиотеками в пути поиска Python
sys.path.append(os.path.abspath(".aiogram_env"))

# Теперь импорты
from aiogram import Bot, Dispatcher, types
from vk_api import VkApi


import asyncio
from aiogram import Bot, Dispatcher, types
from vk_api import VkApi

# --- НАСТРОЙКИ ---
TG_TOKEN = "8726160603:AAGAJho8cTtpBsPaRBiSz3ugdSPL1Rkw1Lc" #токен тг бота
TG_GROUP_ID = -5265520823 # Вставь сюда ID группы с минусом!
VK_TOKEN = "vk1.a.to8EEjO6EzLXBQyRZ7OI9yFpJn4CLYXwXawW9KAhr7VfzTvfO-9EY-HF0b6iA2NzVP_p5QjAkqzl1yO6p7hTiuM3iM5ua1_PwouaQlaaUmNAy0L1zIY317woNL8jjbKA61MATmmU65LSc4guyt_FjxafExqSfAQjTlvz3xqF6SDxL-6Mui4QVExdj9mY8ixPtN9_A37b9KKR5IcSrzZ4Sg" #ключь доступа группы вк
VK_GROUP_ID = "29" # ID Группы только цифры (например: 12345678)

# Инициализация
bot = Bot(token=TG_TOKEN)
dp = Dispatcher()
vk_session = VkApi(token=VK_TOKEN)
vk = vk_session.get_api()

@dp.message()
async def tg_to_vk(message: types.Message):
    # ПРОВЕРКА: обрабатываем сообщение, только если оно из нашей группы
    if message.chat.id != int(TG_GROUP_ID):
        return

    thread_id = message.message_thread_id
    topic_name = "Основной чат"
    
    if thread_id:
        topic_name = f"Ветка №{thread_id}"

    user_name = message.from_user.full_name if message.from_user else "Аноним"
    text_content = message.text if message.text else "[Медиафайл]"

    text = f"{user_name}\n{topic_name}\n\n{text_content}"
    
    try:
        vk.messages.send(
            peer_id=2000000000 + int(VK_GROUP_ID),
            message=text,
            random_id=0
        )
    except Exception as e:
        print(f"Ошибка: {e}")

async def main():
    print("Бот запущен и слушает только нужную группу!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
