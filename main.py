import os
import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message
from flask import Flask
from threading import Thread

# ==================== YOUR CREDENTIALS ====================
# Yahan apni actual Telegram API details paste karein:
API_ID = "34565528"
API_HASH = "b39ea9ecddcb4639c7d0dc1e6e288234"       # Aapka API Hash string quotes (" ") ke andar
BOT_TOKEN = "8931151560:AAFiNR94dqdHB6Xp0lKJpgaJZ18mZAma4ow"     # Aapka Bot Token quotes (" ") ke andar

# Render URL automatic environment se load hoga
SERVER_URL = os.environ.get("RENDER_EXTERNAL_URL", "https://enzoe-file-bot-1.onrender.com")

# ==================== FLASK KEEP-ALIVE SERVER ====================
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is 100% Online & Active 24/7 on Render!"

@app.route('/watch/<int:message_id>')
def watch_file(message_id):
    return f"File Stream Service for Message ID: {message_id}"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

# ==================== PYROGRAM BOT LOGIC ====================
bot = Client(
    "file_to_link_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@bot.on_message(filters.command("start") & filters.private)
async def start_handler(client: Client, message: Message):
    await message.reply_text(
        "👋 **Welcome to Direct Download Link Bot!**\n\n"
        "Mujhe koi bhi Video, Audio, ya Document file bhejo, main instant Fast Download Link bana kar dunga."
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

    download_link = f"{SERVER_URL}/watch/{file_id}"
    
    reply_text = (
        f"✅ **Your File Link is Ready!**\n\n"
        f"📁 **File Name:** `{file_name}`\n\n"
        f"🔗 **Direct Fast Link:**\n{download_link}\n\n"
        f"⚡ *Powered by 24/7 Enzoo's Server*"
    )
    
    await msg.edit_text(reply_text, disable_web_page_preview=True)

# ==================== MAIN EXECUTION FIX ====================
if __name__ == "__main__":
    # 1. Start Flask in Background Thread
    server_thread = Thread(target=run_flask)
    server_thread.daemon = True
    server_thread.start()
    
    # 2. Fix Event Loop for Pyrogram
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    # 3. Start Pyrogram Client
    print("Starting Telegram Bot Client...")
    bot.run()
    
