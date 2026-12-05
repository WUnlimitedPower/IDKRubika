ایول https://github.com/WUnlimitedPower/IDKTelegram اومده هر رباتی رو با این بزنید به راحتی میتونید به تلگرام کانورت کنید.

# Rubika Bot Some Codes for C+V in Projects
## فقط یسری کد برای کپی پیسته 
### In Python

یکم کد برای ساخت بات در پیام‌رسان **روبیکا**، با الهام از `python-telegram-bot`. تمام متدهای رسمی [Rubika Bot API](https://rubika.ir/botapi) پوشش داده شده‌اند و خروجی متدها به‌جای `dict` خام، مدل‌های تایپ‌شده (مثل `Message`، `Chat`، `Update`، `File`) هستند.

**آپدیت جدید:** وبهوک هم اضافه شد (ایول) و الان دکمه شیشه‌ای (InlineKeypad) کامل ساپورت می‌شه. یعنی هم می‌تونی دکمه بفرستی، هم کلیکش رو با هندلر جدا بگیری، هم دکمه/متن پیام رو ویرایش کنی.

## ویژگی‌ها

- ✅ پوشش کامل متدهای Rubika Bot API (`sendMessage`, `sendPoll`, `sendFile`, `getChat` و...)
- ✅ مدل‌های تایپ‌شده برای همه‌ی موجودیت‌ها (`Update`, `Message`, `Chat`, `Bot`, `Keypad`, `InlineMessage`, `Metadata` و...)
- ✅ سیستم Handler و Filter به سبک `python-telegram-bot` (`CommandHandler`, `MessageHandler`, `EventHandler`, `UpdateHandler`, `InlineHandler`, `InlineButtonHandler`)
- ✅ Polling با ذخیره‌ی خودکار `offset_id` بر اساس `username` بات (بدون ذخیره‌ی توکن)
- ✅ وبهوک با ثبت خودکار `ReceiveUpdate` و `ReceiveInlineMessage`
- ✅ تونل رایگان (Cloudflare quick tunnel + fallback خودکار به SSH) با `run_free_webhook`
- ✅ پشتیبانی کامل از دکمه شیشه‌ای: ارسال، دریافت کلیک، ویرایش Keypad و ویرایش متن پیام
- ✅ ارسال فایل دو مرحله‌ای (`requestSendFile` → upload → `sendFile`) با توابع آماده (`send_photo`, `send_video`, `send_voice`, `send_music`, `send_gif`, `send_document`)
- ✅ پشتیبانی از `asyncio`

## نصب

```bash
pip install requests
```

سپس سورس کد را در پروژه‌ی خود کپی کنید (پوشه‌ی `idk_rubika/`).

## ساختار پروژه

```
idk_rubika/
├── __init__.py
├── application.py    # Application (polling، webhook و handlerها)
├── bot.py            # کلاس RubikaBot و متدهای API
├── context.py        # Context و InlineContext
├── conversation.py   # ConversationHandler
├── database.py       # دیتابیس SQLite (شاید دیلیتش کنیم، شاید)
├── enums.py          # همه‌ی Enumها (UpdateTypeEnum, ButtonTypeEnum, ...)
├── example_handlers.py # یه چند تا مثال از هندلر ها
├── file_remove.py    # پاک کردن فایل‌های موقت
├── filters.py        # فیلترها (text, command, button, inline_button, ...)
├── handlers.py       # Handler, MessageHandler, CommandHandler, InlineHandler, ...
├── metadata.py       # تبدیل Markdown/HTML به metadata
├── models.py         # مدل‌های داده (Update, Message, Chat, InlineMessage, ...)
├── storage.py        # OffsetStore (ذخیره‌ی offset_id)
├── serialization.py  # تبدیل مدل‌ها/Enumها به JSON
├── tunnel.py         # تونل رایگان Cloudflare/SSH برای وبهوک
└── webhook.py        # سرور HTTP وبهوک
```

## شروع سریع (Polling)

```python
from idk_rubika import Application, CommandHandler

async def start(update, context):
    if update.new_message:
        await update.new_message.reply_text(
            "سلام! به بات خوش آمدید."
        )


def main():
    app = Application("YOUR_BOT_TOKEN")
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
```

## وبهوک (ایول)

برای وبهوک لازم نیست سرور و دامنه و SSL داشته باشی. `run_free_webhook` خودش:

1. یه سرور محلی بالا می‌آره
2. یه تونل عمومی رایگان می‌سازه (اول Cloudflare، بعد اگه نشد SSH)
3. هر دو endpoint یعنی `ReceiveUpdate` و `ReceiveInlineMessage` رو خودکار ثبت می‌کنه

```python
import os

from idk_rubika import (
    Application,
    CommandHandler,
    InlineButtonHandler,
    Keypad,
)

app = Application(os.getenv("RUBIKA_TOKEN", "YOUR_BOT_TOKEN"))


async def start(update, context):
    keypad = Keypad({"rows": [
        {"buttons": [
            {"id": "yes", "type": "Simple", "button_text": "✅ تایید"},
            {"id": "no",  "type": "Simple", "button_text": "❌ رد"},
        ]}
    ]})
    await context.bot.send_inline_keypad(
        update.chat_id,
        "انتخاب کن:",
        keypad,
    )


async def on_yes(inline, context):
    await inline.reply_text("تایید شد ✅")


app.add_handler(CommandHandler("start", start))
app.add_inline_handler(InlineButtonHandler("yes", on_yes))

app.run_free_webhook(
    port=8787,
    tunnel_mode="auto",       # auto | quick | ssh | none
    secret="idk-best-password",
)
```

نکته‌ها:

- `run_free_webhook` همون `run_webhook` هست، فرقی ندارن.
- اگه خودت دامنه و HTTPS داری، `public_url="https://example.com"` بده تا تونل نسازه.
- اگه Cloudflare توی شبکه‌ات فیلتر بود، `tunnel_mode="ssh"` بذار تا مستقیم بره سراغ SSH. (serveo روی پورت 443 می‌زنه تا روی هاست‌هایی که پورت 22 بسته‌ست هم کار کنه)
- اگه Named Tunnel کلادفلر داری: `tunnel_mode="token"` و `tunnel_token="..."` و `public_url="https://your-domain"`.
- `cloudflared` اول به‌صورت باینری استاتیک از GitHub گرفته می‌شه و اگه نشد از پکیج apt؛ اگه روی هاستت به `dpkg-deb` دسترسی نداشتی هم مشکلی نیست.
- **Self-healer** روشنه: هر چند ثانیه تونل رو چک می‌کنه، اگه پروسه‌ش مرد یا health check رد شد، خودش تونل رو دوباره بالا می‌آره و endpointها رو دوباره ثبت می‌کنه (برای تونل‌های رایگان که بعد از مدتی می‌افتن خیلی به‌کاره).
- به‌صورت پیش‌فرض جواب وبهوک سریع `200` داده می‌شه و هندلر inline در پس‌زمینه اجرا می‌شه. اگه می‌خوای جواب هندلر (مثل `MessageKeypadUpdate`) به روبیکا برگرده، `inline_sync=True` بده.
- لاگ‌ها به‌صورت پیش‌فرض روی `INFO` فعالن؛ اگه چیزی کار نکرد، اول لاگ `Inline click ... button=...` یا `Received update ...` رو چک کن.

## دکمه شیشه‌ای (InlineKeypad)

ارسال دکمه:

```python
keypad = Keypad({"rows": [
    {"buttons": [
        {"id": "yes", "type": "Simple", "button_text": "✅ تایید"},
        {"id": "no",  "type": "Simple", "button_text": "❌ رد"},
    ]}
]})

await context.bot.send_inline_keypad(chat_id, "یه انتخاب کن:", keypad)
```

گرفتن کلیک با هندلر:

```python
from idk_rubika import InlineHandler, InlineButtonHandler, filters

# ساده‌ترین حالت: فقط یه دکمه‌ی مشخص
app.add_inline_handler(InlineButtonHandler("yes", on_yes))

# یا با فیلتر دلخواه
app.add_inline_handler(
    InlineHandler(on_yes, filters.inline_button(["yes", "ok"]))
)
```

چیزهایی که `InlineMessage` بهت می‌ده:

```python
inline.button_id       # id دکمه‌ای که کلیک شده
inline.chat_id
inline.message_id
inline.sender_id
inline.text

await inline.reply_text("جواب")
await inline.edit_keypad(new_keypad)   # ویرایش همون دکمه‌ها
await inline.edit_text("متن جدید")      # ویرایش متن پیام
```

همچنین می‌تونی از داخل هندلر، مدل `MessageKeypadUpdate` یا `MessageTextUpdate` رو `return` کنی تا به‌عنوان پاسخ وبهوک به روبیکا برگرده.

فیلترهای مربوطه:

```python
filters.inline                # خود کلیک دکمه شیشه‌ای
filters.inline_button("yes")  # کلیک با button_id مشخص
filters.inline_text("تایید")
filters.button("start")       # دکمه‌های ChatKeypad پایین صفحه
filters.any_button            # هر کلیکی که button_id داشته باشه
```

## نمونه‌ی تست همه‌ی متدها

یک پوشه به اسم `test_bot/` هست که هر دکمه‌اش یک متد API را تست می‌کند. پوشه‌ی `assets/` را کنار `main.py` بسازید و فایل‌های تستی را داخلش بگذارید:

```
test_bot/
├── main.py
└── assets/
    ├── sample.jpg
    ├── sample.mp4
    ├── sample.mp3
    ├── sample.gif.mp4
    └── sample.pdf
```

> اگر فایل‌های نمونه ندارید، می‌توانید از هر فایل کوچکی با همان پسوند استفاده کنید. فقط حجم‌ها را در نظر بگیرید: عکس حداکثر ۱۰MB، بقیه حداکثر ۵۰MB.

### اجرا

```bash
cd test_bot
python main.py
```

بات ابتدا `getMe` می‌زند، `username` را می‌گیرد، `offsets/{username}.json` را می‌سازد/می‌خواند، و از همان offset شروع به polling می‌کند. با `/start` منوی تست باز می‌شود.

همچنین فایل `testinline.py` یه نمونه‌ی آماده برای تست وبهوک و دکمه شیشه‌ای هست. فقط توکنش رو از env بخون، هاردکدش نکن.

## نکته‌ها

- **توکن ذخیره نمی‌شود.** فقط `offset_id` در `offsets/{username}.json` ذخیره می‌شود.
- **`offsets/` را در `.gitignore` بگذارید.** (توی همین ریپو هست)
- برای وبهوک دستی هم می‌تونی از `update_bot_endpoints` استفاده کنی (نیازمند سرور HTTPS عمومی).
- `run_free_webhook` خودش endpointها رو ثبت می‌کنه؛ اگه بعداً polling زدی، یادت باشه endpointهای قبلی ممکنه هنوز پیش روبیکا ثبت باشن.
- اسم متد ویرایش دکمه توی مستندات روبیکا یه‌کم قاطیه (`editMessageKeypad` / `editInlineKeypad` / `editMessageText`). برای همین `edit_inline_keypad` اول `editMessageKeypad` رو می‌زنه و اگه جواب نداد `editInlineKeypad` رو امتحان می‌کنه.
- برای مشاهده‌ی همه‌ی مدل‌ها و Enumها، به `idk_rubika/models.py` و `idk_rubika/enums.py` مراجعه کنید.