# Multi Video Downloader

I built this Telegram bot for personal use. I send it a link from Instagram, TikTok, or YouTube, and it sends the video back in the chat.

The bot uses Python, aiogram, and yt-dlp. I plan to deploy it on [Railway](https://railway.com/) so it can run even when my laptop is off.

## Running the bot locally

If you'd like to run your own copy, follow these steps. The commands below use Python 3.12 on Linux or macOS.

### 1. Clone the repository

```bash
git clone https://github.com/artem-boyko/multi_video_downloader.git
cd multi_video_downloader
```

### 2. Set up a virtual environment and install dependencies

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install aiogram python-dotenv yt-dlp
```

### 3. Add your Telegram bot token

Open [@BotFather](https://t.me/BotFather) in Telegram, send `/newbot`, and follow the prompts. Create a file named `.env` next to `main.py` and add this line, replacing the placeholder with your token:

```dotenv
BOT_TOKEN=your_bot_token_here
```

Keep your token private. Make sure `.env` is listed in `.gitignore` before committing any changes.

### 4. Start the bot

```bash
python main.py
```

Open your bot in Telegram, tap **Start**, and send it a public video link. Keep the terminal running while you use the bot. Press **Ctrl+C** to stop it.
