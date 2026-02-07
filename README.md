# Telegram Trading Signal Bot

## Files to Upload to GitHub
- `bot.py`
- `config.py`
- `strategy.py`
- `data.py`
- `requirements.txt`
- `.gitignore`
- `.env.example` (template for environment variables)

## Deployment on Hostinger

### Step 1: Upload to GitHub
1. Create a new GitHub repository (public or private)
2. Upload the files listed above
3. DO NOT upload `.env` file (it's in .gitignore)

### Step 2: Deploy on Hostinger
1. Login to Hostinger control panel
2. Go to **VPS** or **Cloud Hosting** section
3. Connect via SSH or use File Manager

### Step 3: Clone and Setup
```bash
# Clone your repository
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO

# Install Python dependencies
pip install -r requirements.txt

# Create .env file with your credentials
nano .env
```

### Step 4: Configure .env
Copy from `.env.example` and fill in your actual values:
```
BOT_TOKEN=YOUR_BOT_TOKEN
CHANNEL_ID=-1003823237985
API_KEY_1=599adafdde1e4cbd84bdcce1052437a6
API_KEY_2=4650c6d3d678475ead53fa484bf31e12
```

### Step 5: Run the Bot
```bash
# Run in background
nohup python bot.py > bot.log 2>&1 &

# Check if running
ps aux | grep bot.py

# View logs
tail -f bot.log
```

### Step 6: Keep Bot Running (use screen or systemd)
```bash
# Using screen (recommended)
screen -S trading-bot
python bot.py
# Press Ctrl+A then D to detach
# To reattach: screen -r trading-bot
```

## Requirements
- Python 3.8+
- Active internet connection
- TwelveData API keys
- Telegram Bot Token
