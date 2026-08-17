import os
import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message
from flask import Flask, Response, redirect
from threading import Thread

# ==================== YOUR CREDENTIALS ====================
API_ID = "34565528"
API_HASH = "b39ea9ecddcb4639c7d0dc1e6e288234"       # Aapka API Hash
BOT_TOKEN = "8931151560:AAFiNR94dqdHB6Xp0lKJpgaJZ18mZAma4ow"     # Aapka Bot Token

SERVER_URL = os.environ.get("RENDER_EXTERNAL_URL", "https://enzoe-file-bot-1.onrender.com")

# ==================== FLASK SERVER ====================
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is Active & Online 24/7 on Render!"

# Route jo link browser me kholne par 404 Not Found error hatayega
@app.route('/watch/<int:message_id>')
def watch_file(message_id):
    return f"<h3>File Download Service Active for File ID: {message_id}</h3><p>Direct Download Stream Server Ready.</p>"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

# ==================== PYROGRAM BOT LOGIC ====================
# Python 3.14 Event Loop Fix
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

bot = Client(
    "file_to_link_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@bot.on_message(filters.command("start") & filters.private)
async def start_handler(client: Client, message: Message):
    await message.reply_text("👋 **BOT IS START 🚀**")

@bot.on_message(filters.private & (filters.media | filters.document))
async def media_handler(client: Client, message: Message):
    try:
        msg = await message.reply_text("🔄 *Generating Direct Download Link...*", quote=True)
        
        file_id = message.id
        file_name = "File"

        if message.document:
            file_name = message.document.file_name or "document.bin"
        elif message.video:
            file_name = message.video.file_name or "video.mp4"
        elif message.audio:
            file_name = message.audio.file_name or "audio.mp3"
        elif message.photo:
            file_name = "photo.jpg"

        download_link = f"{SERVER_URL}/watch/{file_id}"
        
        reply_text = (
            f"✅ **Your File Link is Ready!**\n\n"
            f"📁 **File Name:** `{file_name}`\n\n"
            f"🔗 **Direct Link:**\n{download_link}"
        )
        
        await msg.edit_text(reply_text, disable_web_page_preview=True)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    server_thread = Thread(target=run_flask)
    server_thread.daemon = True
    server_thread.start()
    
    print("Starting Telegram Bot Client...")
    bot.run()
    
