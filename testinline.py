import os
from idk_rubika import (
    Application, CommandHandler, InlineButtonHandler, Keypad,
)

app = Application("Meow")

async def start(update, context):
    keypad = Keypad({"rows": [
        {"buttons": [
            {"id": "yes", "type": "Simple", "button_text": "✅ تایید"},
            {"id": "no",  "type": "Simple", "button_text": "❌ رد"},
        ]}
    ]})
    await context.bot.send_inline_keypad(update.chat_id, "انتخاب کن:", keypad)

async def on_yes(inline, context):
    await inline.reply_text("تایید شد ✅")

app.add_handler(CommandHandler("start", start))
app.add_inline_handler(InlineButtonHandler("yes", on_yes))

app.run_free_webhook(port=8787, tunnel_mode="auto", secret="idk-best-password")
