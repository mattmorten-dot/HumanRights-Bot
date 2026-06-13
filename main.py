import asyncio
import os
import feedparser
import google.generativeai as genai
from aiogram import Bot
from dotenv import load_dotenv  # این خط حتماً باید باشد

# بارگذاری متغیرها از فایل .env
load_dotenv() 

# تنظیمات اصلی
bot = Bot(token=os.getenv("BOT_TOKEN"))
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

async def main():
    print("در حال تست اتصال به RSS...")
    feed = feedparser.parse("https://www.mojahedin.org/rss/fa")
    
    if feed.entries:
        title = feed.entries[0].title
        print(f"خبر پیدا شد: {title}")
        
        # استفاده از مدل رسمی جمینای
        model = genai.GenerativeModel('gemini-pro')
        response = await model.generate_content_async(f"این خبر را با رویکرد زن، مقاومت، آزادی بازنویسی کن: {title}")
        
        await bot.send_message(os.getenv("CHANNEL_ID"), response.text)
        print("ارسال به کانال با موفقیت انجام شد.")
    else:
        print("خطا: خبری در RSS یافت نشد.")

if __name__ == "__main__":
    asyncio.run(main())