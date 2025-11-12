import telebot
from telebot import types

bot = telebot.TeleBot('8417622091:AAHdvX20wu-nSl210qhESBOykyZ5cpzazC0')

@bot.message_handler(commands=['start'])
def start(message):
    kb = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton(text='🛒ПРАЙС ЛИСТ🛒', callback_data='btn1')
    btn2 = types.InlineKeyboardButton(text='🚛СВЯЗАТЬСЯ С МЕНЕДЖЕРОМ🚛', callback_data='btn2')
    btn3 = types.InlineKeyboardButton(text='💯ОТЗЫВЫ💯', callback_data='btn3')
    kb.add(btn1,btn2,btn3)
    file = open('photo1.png', 'rb')
    bot.send_photo(message.chat.id, file, "<b>👋Привет!- Мы рады видеть тебя в</b> <u>EAGLE SHOP!</u>❤️\n \n🛍️<b>Официальные поставки от брендов ELFBAR и HQD — гарантия оригинала.\n \n❤️‍🔥Эксклюзив, который не повторится — модели, доступные только в нашем магазине.</b>❤️‍🔥\n \n <blockquote><b>·Доступные цены без переплат\n \n ·Онлайн-поддержка 24/7 \n \n ·Гарантия качества и оригинальности</b></blockquote> \n \n <b>💼📊Работаем 24/7, чтобы твои любимые вкусы были всегда под рукой — для тебя и тех, кто рядом.</b> \n \n <blockquote><b>⛓️Ссылка на канал: https://t.me/+Hq7K1F2h2Tw5ZDEy</b></blockquote>", parse_mode='HTML', reply_markup=kb)

@bot.callback_query_handler(func=lambda callback: callback.data)
def check_callback_data(callback):
    if callback.data == 'btn1':
        kb1 = types.InlineKeyboardMarkup(row_width=1)
        btn2 = types.InlineKeyboardButton(text='🚛СВЯЗАТЬСЯ С МЕНЕДЖЕРОМ🚛', callback_data='btn2')
        kb1.add(btn2)
        bot.send_message(callback.message.chat.id, '<b>ПРАЙС ЛИСТ EAGLE®</b>\n \n<b>💨ЖИДКОСТИ ELFIQ:</b>\n<blockquote><b>Apple Pear-15€\nBlackberry Lemon-15€\nBlue Razz Lemonade-15€\nGrape Cherry-15€\nGreen Grape Rose-15€\nJasmine Raspberry-15€\nPina Colada-15€\nPink Grapefruit-15€\nSour Apple Spearmint-15€\nStrawberry Cherry Lemon-15€\nStrawberry kiwi-15€\nWatermelon Cherry-15€</b></blockquote>\n \n <b>💨ЖИДКОСТИ HQD:</b>\n <blockquote><b>Black ice-15€\nBlueberry cherry cranberry-15€\nBlueberry raspberry-15€\nBlueberry sour raspberry-15€\nIce mint-15€\nLemon lime-15€\nStrawberry raspberry cherry ice-15€</b></blockquote>',parse_mode='HTML',reply_markup=kb1)
    elif callback.data == 'btn2':
        file2 = open('photo3.png', 'rb')
        bot.send_photo(callback.message.chat.id, file2, '↘️КОНТАКТ МЕНЕДЖЕРА↙️\n \n<blockquote><b>🏙️ MANNHEIM 🏙️ • 🏰 HEIDELBERG 🏰 • 🏛️ KARLSRUHE 🏛️</b></blockquote>\n@otveeeet7\n \n<b>⚠️ Не нашли свой город?</b>\n<blockquote><b>✅ Доставка по почте по всей Европе!</b></blockquote>\n\n<blockquote><b>✨ Все надписи кликабельны — нажмите, чтобы связаться с менеджером.</b></blockquote>', parse_mode='HTML')
    elif callback.data == 'btn3':
        file3 = open('photo2.png', 'rb')
        bot.send_photo(callback.message.chat.id, file3, '<b>Отзывы говорят сами за себя — сервис, скорость, цены⚡️</b>\n<blockquote><b>💜Наши покупатели уже оценили качество, скорость доставки и крутые цены.</b></blockquote>\n<blockquote><b>https://t.me/+QlmFcelP5aE0YWQ6</b></blockquote>\n\n<b>Мы гарантируем полную оригинальность товара🔝\n<blockquote>В случае любого брака мы заменяем Вам товар на новый</blockquote></b>', parse_mode='HTML')


bot.polling(none_stop=True)