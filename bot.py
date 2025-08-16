import telebot
import random

# 🔑 Your Telegram Bot Token from BotFather
TELEGRAM_TOKEN = "7444430763:AAHy9L5t0C3YyMqpyuj1hXWKDSaYETk78d0"

bot = telebot.TeleBot(TELEGRAM_TOKEN)

# /start command
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, 
        "🚀 GM! I'm your AI-powered Demo Hype Bot!\n\n"
        "Type anything and I’ll hype you up with crypto vibes 💎🔥\n"
        "Send /meme to get a random crypto meme 🎭"
    )

# /meme command - sends a random crypto meme
@bot.message_handler(commands=['meme'])
def send_meme(message):
    memes = [
        "https://i.imgflip.com/5xni2v.jpg",   # HODL meme
        "https://i.imgflip.com/5xnjch.jpg",   # To the moon meme
        "https://i.imgflip.com/5xnlxg.jpg",   # Bear vs Bull
        "https://i.imgflip.com/5xnm1a.jpg",   # Wen Lambo
        "https://i.imgflip.com/5xnn7r.jpg"    # Diamond Hands
    ]
    meme_url = random.choice(memes)
    bot.send_photo(message.chat.id, meme_url, caption="🔥 Here’s your meme!")

# Handle all text messages
@bot.message_handler(func=lambda message: True)
def hype_reply(message):
    replies = [
        "🚀 To the moon fam! 🌕",
        "💎 HODL strong, we’re just starting! 🔥",
        "🐂 Bullish vibes only, let’s pump it 📈",
        "⚡️ Community is power, and we’re unstoppable! 🙌",
        "💰 Wen Lambo? Wen Moon? SOON 🚗🌙",
        "🔥 The grind never stops. We build, we moon! 🛠️",
        "🪙 Crypto fam stays winning 🏆",
        "🎯 Stay focused, success loading...",
        "🐳 Whales watching 👀",
        "🙌 Together, we moon!",
        "⚡ Energy high, vibes bullish!",
        "🚀 Don’t stop, can’t stop the hype!",
    ]
    bot.reply_to(message, random.choice(replies))

print("✅ Demo Hype Bot is running...")
bot.polling()