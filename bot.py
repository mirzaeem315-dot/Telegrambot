import telebot

TOKEN = "8854990175:AAHVrCtsRqqt6GHeDtQ6K3qfFJLVXWZsMZc"
bot = telebot.TeleBot(TOKEN)

# 🧠 اینجا محصولات رو خودت اضافه می‌کنی
# فقط همین بخش رو پر کن
products = {
    "113002": {
        "name": "شومیز مورگان طرح ریلی",
        "color": "مشکی مخصوص محرم",
        "size": "فری سایز",
        "price": "728/000"
    },

    "114004": {
        "name": "شومیز ینزی ساده کوتاه",
        "color": "مشکی مخصوص محرم ",
        "size": "فری سایز",
        "price": ""
    }
}

user_data = {}

# 👋 خوش آمدگویی
@bot.message_handler(commands=['start'])
def start(message):

    user_data[message.chat.id] = {}

    welcome = """
🌟 سلام عزیز دل! خوش اومدی 🤍

  از اعتماد شما به حریرﭘوش قدردانیم  😊
برای مشاهده اطلاعات محصول، فقط کد محصول رو ارسال کن 👇
"""

    bot.send_message(message.chat.id, welcome)

# 📦 دریافت کد محصول
@bot.message_handler(func=lambda message: True)
def get_product(message):
    chat_id = message.chat.id
    code = message.text.strip()

    if code in products:
        p = products[code]
        user_data[chat_id] = {"code": code}

        text = f"""
📦 اطلاعات محصول:

🛍 نام: {p['name']}
🎨 رنگ بندی: {p['color']}
📏 سایز بندی: {p['size']}
💰 قیمت: {p['price']}

اگر خواستی سفارش بدی،یا حضوری تشریف بیار مغازه ما یا از طریق ربات ثبت سفارش کنید با شما تماس گرفته میشه
 😊
"""

        bot.send_message(chat_id, text)

    else:
        bot.send_message(chat_id, "❌ این کد محصول وجود ندارد!")

print("Bot is running...")
bot.infinity_polling()
