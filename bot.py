import os
import threading
from flask import Flask
import telebot

# ضع التوكن الذي أخذته من BotFather مكان الجملة التالية
TOKEN = "9162833678:AAFMyM0Txd9bDDOSlmv_MMt2NcxlnrEftGw"
bot = telebot.TeleBot(TOKEN)

# أمر البداية /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك! البوت يعمل بنجاح على Render 🚀")

# الرد على أي رسالة نصية
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"وصلتني رسالتك: {message.text}")

# --- سيرفر ويب بسيط حتى يقبل Render تشغيل البوت ---
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

if __name__ == "__main__":
    # تشغيل السيرفر في الخلفية
    threading.Thread(target=run_web).start()
    # تشغيل البوت
    bot.infinity_polling()

