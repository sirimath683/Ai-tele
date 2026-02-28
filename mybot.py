import google.generativeai as genai
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# --- ඔයාගේ විස්තර ---
TELEGRAM_TOKEN = '8781555655:AAGM8Wmy8AoWMEUoPhn8UVUZkGF53KFNCZ0'
GEMINI_API_KEY = 'AIzaSyBHmRh0B8TCOXLakU5dIV8cSWulW8_-vb0'
BOT_NAME = "DTZ CHATBOT"
POWERED_BY = "Sirimath"
# -----------------

# Gemini AI සෙටප් කිරීම
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_msg = (
        f"🤖 **{BOT_NAME}** වෙත සාදරයෙන් පිළිගන්න!\n\n"
        f"මම SIRIMATH AI මගින් බලගන්වන ලද දියුණු චැට් බොට් කෙනෙක්. 🤯 "
        f"ඕනෑම දෙයක් මාගෙන් අසන්න.\n\n"
        f"🛡️ _Powered by {POWERED_BY}_"
    )
    await update.message.reply_text(welcome_msg, parse_mode='Markdown')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    
    # Typing action එක පෙන්වීම
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    
    try:
        # Gemini AI එකෙන් පිළිතුර ලබා ගැනීම
        response = model.generate_content(user_text)
        reply = response.text
        
        # පිළිතුර අගට 'Powered by Sirimath' කෑල්ල එකතු කරමු (විකල්පයක් ලෙස)
        final_reply = f"{reply}\n\n---\n✨ *{BOT_NAME}* | _Powered by {POWERED_BY}_"
        
    except Exception as e:
        print(f"Error: {e}")
        final_reply = "සමාවෙන්න, මොකක් හරි ගැටලුවක්  😅"

    await update.message.reply_text(final_reply, parse_mode='Markdown')

if __name__ == '__main__':
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    
    print(f"--- {BOT_NAME} පණගැන්වුණා ---")
    print(f"Developed for: {POWERED_BY}")
    app.run_polling()