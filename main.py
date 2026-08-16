import os
import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message
from flask import Flask
from threading import Thread

# ==================== YOUR CREDENTIALS ====================
API_ID = 34565528                     # Aapka Telegram API ID
API_HASH = "b39ea9ecddcb4639c7d0dc1e6e288234"       # Aapka API Hash
BOT_TOKEN = "8931151560:AAFiNR94dqdHB6Xp0lKJpgaJZ18mZAma4ow"     # Aapka Bot Token

# Render par deploy karne ke baad mila hua HTTPS URL yahan daalein:
SERVER_URL = os.environ.get("RENDER_EXTERNAL_URL", "https://your-bot-name.onrender.com")

# ==================== FLASK KEEP-ALIVE SERVER ====================
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is 100% Online & Active 24/7 on Render!"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# ==================== TELEGRAM BOT LOGIC ====================
bot = Client(
    "file_to_link_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@bot.on_message(filters.command("start") & filters.private)
async def start_handler(client: Client, message: Message):
    await message.reply_text(
        "👋 **Welcome to File to Link Bot!**\n\n"
        "Mujhe koi bhi Video ya File bhejien, main instant Direct Download Link bana dunga ⚡."
    )

@bot.on_message((filters.document | filters.video | filters.audio | filters.photo) & filters.private)
async def media_handler(client: Client, message: Message):
    msg = await message.reply_text("🔄 *Generating Direct Download Link...*", quote=True)
    
    file_id = message.id
    file_name = "File"
    
    if message.document:
        file_name = message.document.file_name
    elif message.video:
        file_name = message.video.file_name or "video.mp4"
    elif message.audio:
        file_name = message.audio.file_name or "audio.mp3"

    # HTTPS Secure URL
    download_link = f"{SERVER_URL}/watch/{file_id}"
    
    reply_text = (
        f"✅ **Your File Link is Ready!**\n\n"
        f"📁 **File Name:** `{file_name}`\n\n"
        f"🔗 **Direct Fast Download Link:**\n{download_link}\n\n"
        f"⚡ *Active 24/7 Server*"
    )
    
    await msg.edit_text(reply_text, disable_web_page_preview=True)

if __name__ == "__main__":
    t = Thread(target=run_flask)
    t.daemon = True
    t.start()
    
    print("Bot starting...")
    bot.run()
