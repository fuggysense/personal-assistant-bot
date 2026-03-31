# Personal Assistant Bot - VPS Deployment Guide

## Overview
This guide explains how to deploy your personal assistant bot to a Contabo VPS using screen sessions for persistence.

## Prerequisites
- Contabo VPS with Ubuntu/Debian
- SSH access to your VPS
- Root or sudo privileges
- Your API keys ready:
  - Kilo API Gateway key
  - Telegram Bot Token
  - One CLI (already installed on your local machine)

## Step 1: Prepare Your VPS

### 1.1 Connect to Your VPS
```bash
ssh root@167.86.97.68
# or use your specific username
ssh your_username@167.86.97.68
```

### 1.2 Update System and Install Dependencies
```bash
# Update package lists
apt update && apt upgrade -y

# Install required system packages
apt install -y git python3-pip python3-venv python3-full screen nodejs npm

# Install Node.js LTS (for One CLI)
curl -fsSL https://deb.nodesource.com/setup_lts.x | bash -
apt-get install -y nodejs
```

## Step 2: Transfer and Setup the Application

### 2.1 Transfer Files to VPS
From your local machine:
```bash
scp personal_assistant.tar.gz root@167.86.97.68:/root/
# or for specific user
scp personal_assistant.tar.gz your_username@167.86.97.68:/home/your_username/
```

### 2.2 Extract and Setup on VPS
```bash
# On your VPS
mkdir -p ~/personal_assistant
cd ~/personal_assistant
tar -xzf ~/personal_assistant.tar.gz
cd personal_assistant

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Install One CLI globally (if not already on VPS)
npm install -g @withone/cli
```

### 2.3 Configure Environment Variables
```bash
# Copy the example env file
cp .env.example .env 2>/dev/null || touch .env

# Edit .env with your actual values
nano .env
```

Add these lines to your .env file:
```
KILO_API_KEY=your_kilo_api_key_here
KILO_BASE_URL=https://api.kilo.ai/api/gateway
KILO_MODEL=kilo-auto/free
TELEGRAM_BOT_TOKEN=7942661873:AAH6E5E6-S0X5mUL_DJadjc5NuR5bYv-OcM
TELEGRAM_CHAT_ID=jerelongbot
ONE_CLI_PATH=/usr/local/bin/one
```

> **Security Note**: The .env file contains sensitive API keys. Ensure proper file permissions:
> ```bash
> chmod 600 .env
> ```

## Step 3: Test the Application Locally on VPS
```bash
# Still in ~/personal_assistant directory
source venv/bin/activate

# Test CLI version (will exit after hello/quit)
echo -e "hello\nquit" | PYTHONPATH=. python3 src/personal_assistant_main.py

# You should see:
# Personal Assistant started. Type 'quit' to exit.
# You can also interact via Telegram if configured.
# You: 
# Assistant: Hello! How can I help you today?
# You: Goodbye!
```

## Step 4: Run with Screen (Recommended for Persistence)
```bash
# Start a new screen session
screen -S personal_assistant

# Inside screen:
source venv/bin/activate
cd ~/personal_assistant
PYTHONPATH=. python3 src/personal_assistant_main.py

# To detach from screen (leave it running):
# Press Ctrl+A, then D

# To reattach later:
screen -r personal_assistant

# To list screen sessions:
screen -ls

# To kill a session:
screen -X -S personal_assistant quit
```

## Step 5: Run Telegram Bot (Alternative)
If you prefer to run the Telegram bot instead of CLI:
```bash
screen -S telegram_bot
source venv/bin/activate
cd ~/personal_assistant
PYTHONPATH=. python3 src/utils/telegram_bot.py
# Ctrl+A, D to detach
```

## Step 6: Systemd Service (Alternative to Screen)
Create a systemd service for automatic startup:

```bash
# Create service file
sudo nano /etc/systemd/system/personal-assistant.service
```

Add this content:
```ini
[Unit]
Description=Personal Assistant Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/personal_assistant
Environment=PATH=/root/personal_assistant/venv/bin
ExecStart=/root/personal_assistant/venv/bin/python src/personal_assistant_main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Then enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable personal-assistant
sudo systemctl start personal-assistant
sudo systemctl status personal-assistant
```

## Step 7: Security Considerations

### 7.1 Firewall Setup (Optional but Recommended)
```bash
# Install ufw if not present
apt install -y ufw

# Allow SSH
ufw allow 22/tcp

# Enable firewall
ufw enable
```

### 7.2 Fail2Ban for SSH Protection
```bash
apt install -y fail2ban
systemctl enable fail2ban
systemctl start fail2ban
```

### 7.3 Regular Updates
```bash
# Set up automatic security updates (optional)
apt install -y unattended-upgrades
dpkg-reconfigure -plow unattended-upgrades
```

## Step 8: Using One CLI Integrations

Your bot now has access to 250+ platforms via One CLI. To test:

```bash
# List your connected platforms
one list

# Search for Gmail actions
one actions search gmail "send email"

# Execute an action (example)
# one actions execute gmail <action_id> <connection_key>
```

### Available Platforms from Your One CLI:
- Google Calendar (connected)
- Notion (connected)  
- Gmail (connected)
- And 249+ more available via `one platforms`

## Step 9: Maintenance and Updates

### 9.1 Viewing Logs
```bash
# If using screen, reattach to see output
screen -r personal_assistant

# If using systemd
journalctl -u personal-assistant -f
```

### 9.2 Updating Code
```bash
# Pull new code (if using git)
git pull origin main

# Or transfer updated tar.gz
scp personal_assistant.tar.gz root@167.86.97.68:/root/
tar -xzf personal_assistant.tar.gz
```

### 9.3 Restarting Services
```bash
# Screen: reattach and restart manually
# Systemd
sudo systemctl restart personal-assistant
```

## Step 10: Testing Your Telegram Bot

1. Find your bot on Telegram (search by the bot username you got from @BotFather)
2. Send `/start` to begin
3. Try sending a message like "Hello, how are you?"
4. Test integrations: "Can you help me send an email?" or "What's on my calendar today?"

## Troubleshooting

### Common Issues:
1. **ModuleNotFoundError**: Ensure you're in the correct directory and have set `PYTHONPATH=.`
2. **Permission denied on .env**: Run `chmod 600 .env`
3. **One CLI not found**: Ensure Node.js is installed and run `npm install -g @withone/cli`
4. **Telegram bot not responding**: Check TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID in .env
5. **Kilo API errors**: Verify KILO_API_KEY and internet connectivity

### Log Locations:
- Screen session: Reattach to see real-time output
- Systemd: `journalctl -u personal-assistant`
- Errors are also logged to console output

## Next Steps After Deployment

1. **Add more integrations**: Explore other platforms with `one platforms`
2. **Enhance memory**: Add long-term storage for user preferences
3. **Add scheduling**: Use the schedule library for reminders
4. **Web search capabilities**: Integrate with search APIs
5. **Custom skills**: Create specialized agents for specific tasks

Your personal assistant is now ready to help you with daily tasks, integrated with your favorite services, and running securely on your VPS!
