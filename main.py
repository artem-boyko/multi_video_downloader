from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import CommandStart
from dotenv import load_dotenv
from yt_dlp.utils import DownloadError
from urllib.parse import urlsplit
import asyncio 
import yt_dlp
import os


load_dotenv()


bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()


ALLOWED_DOMAINS = {
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "youtu.be",
    "instagram.com",
    "www.instagram.com",
    "tiktok.com",
    "www.tiktok.com",
    "vm.tiktok.com",
    "vt.tiktok.com",
}


def is_valid_url(url):
    try:
        parsed = urlsplit(url)

        return (
            parsed.scheme == "https"
            and parsed.hostname in ALLOWED_DOMAINS
            and parsed.port in (None, 443)
            and parsed.username is None
            and parsed.password is None
        )
    except ValueError:
        return False


def download_video(url, msg: Message):
    options = {
        "outtmpl": "downloads/%(id)s.%(ext)s",
        "format": "best[ext=mp4]/best",
        "quiet": True,
    }

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)
            return (True, ydl.prepare_filename(info))

    except DownloadError as e:
        return (False, f"Failed to download the video: {e}")


async def download(url, msg: Message):
    return await asyncio.to_thread(download_video, url, msg)


@dp.message(CommandStart())
async def start(msg: Message):
    await msg.answer(
        text=(
            "Welcome to a Telegram bot that lets you download videos from YouTube, Instagram, and TikTok without watermarks!\n\n"
            "<blockquote>To download a video, simply send the link</blockquote>"
        ),
        parse_mode="HTML"
    )


@dp.message(F.text)
async def get_msg(msg: Message):
    url = msg.text.strip()

    if not is_valid_url(url):
        await msg.answer("Invalid url")
        return

    del_msg = await msg.answer(text="<i>Downloading video...</i>", parse_mode="HTML")

    success, result = await download(url, msg)

    if success:
        try:
            await msg.answer_video(video=FSInputFile(result))
        finally:
            os.remove(result)
            await del_msg.delete()
    else:
        await del_msg.delete()
        await msg.answer(result)


async def main():
    await dp.start_polling(bot)


asyncio.run(main())

# hello 