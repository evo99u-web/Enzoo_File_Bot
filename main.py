import os
import asyncio
from pyrogram import Client, filters
from flask import Flask, redirect
from threading import Thread

# ==================== YOUR CREDENTIALS ====================
API_ID = "34565528"
API_HASH = "b39ea9ecddcb4639c7d0dc1e6e288234"
BOT_TOKEN = "8931151560:AAFiNR94dqdHB6Xp0lKJpgaJZ18mZAma4ow"

SERVER_URL = os.environ.get("RENDER_EXTERNAL_URL", "https://your-bot-name.onrender.com")

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is 100% Online & Active 24/7!"

# NAYA ROUTE: Ye 404 error fix karega
@app.route('/watch/<int:message_id>')
def watch_file(message_id):
    # Filhal hum user ko file ke message par redirect kar rahe hain
    # Isse file browser mein open ho jayegi
    return redirect(f"https://t.me/c/-1004422514425/{message_id}")

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# ==================== PYROGRAM BOT ====================
bot = Client(
    "file_to_link_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@bot.on_message(filters.command("start"))
async def start_handler(client, message):
    await message.reply_text("👋 Bot is Active! 🚀")

@bot.on_message((filters.document | filters.video | filters.audio) & filters.private)
async def media_handler(client, message):
    msg = await message.reply_text("🔄 *Generating Link...*", quote=True)
    # Link generate karein
    link = f"{SERVER_URL}/watch/{message.id}"
    await msg.edit_text(f"✅ **Link Ready:**\n{link}")

if __name__ == "__main__":
    t = Thread(target=run_flask)
    t.daemon = True
    t.start()
    
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    bot.run()
    
