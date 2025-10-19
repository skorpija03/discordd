# Discord Member Leave Tracker

A Discord bot that monitors your server and sends notifications via webhook whenever a member leaves.

## Features

- 🔔 **Automatic notifications** when members leave your Discord server
- 💬 **Webhook integration** to post messages in any channel
- ⏰ **24/7 uptime** with built-in keep-alive server
- 🔐 **Secure** environment variable configuration
- 📝 **Detailed logging** for debugging and monitoring

## Setup

### 1. Discord Bot Configuration

You've already configured the bot token! But for reference, here's what was needed:

**Discord Developer Portal Setup:**
1. Go to https://discord.com/developers/applications
2. Select your bot application
3. Under "Bot" section:
   - ✅ Enable "Server Members Intent" (CRITICAL - without this, the bot won't detect member leaves)
   - ✅ Enable "Presence Intent" 
   - ✅ Enable "Message Content Intent"

**Invite the bot to your server:**
Use this URL (replace YOUR_CLIENT_ID with your bot's client ID):
```
https://discord.com/api/oauth2/authorize?client_id=YOUR_CLIENT_ID&permissions=0&scope=bot
```

### 2. Environment Variables (Already Configured ✅)

Your bot is using these secrets from Replit Secrets:
- `DISCORD_TOKEN` - Your bot's authentication token
- `SERVER_ID` - Your server ID (923292957900177478)
- `WEBHOOK_URL` - The webhook URL for posting notifications

### 3. Running the Bot

The bot is currently running! You can see it in the Console tab. When it starts, you'll see:
```
Bot je prijavljen kao [Your Bot Name]
Praćenje servera: 923292957900177478
Bot je spreman za rad!
```

## How It Works

1. **Keep-Alive Server**: A Flask web server runs on port 5000 to keep the bot alive on Replit
2. **Discord Connection**: The bot connects to Discord and monitors your server
3. **Member Leave Detection**: When someone leaves, the `on_member_remove` event triggers
4. **Webhook Notification**: A formatted message is sent to your Discord channel via webhook

## Message Format

When a member leaves, this message is posted:
```
💔 [Username]#[Discriminator] je napustio Nova Kuca Online Gaming Community discord server!
```

## Troubleshooting

### Bot not detecting member leaves?
- Make sure "Server Members Intent" is enabled in the Discord Developer Portal
- Verify the bot has been added to your server
- Check that SERVER_ID matches your server's ID

### Webhook messages not appearing?
- Verify the WEBHOOK_URL is correct
- Check the webhook's channel hasn't been deleted
- Look at the console logs for error messages

### Bot going offline?
The keep-alive server on port 5000 helps maintain uptime on Replit. For guaranteed 24/7 uptime, consider:
- Using Replit's "Always On" feature
- Deploying to a Reserved VM

## Console Logs

The bot logs important events:
- ✅ Successful webhook sends
- ❌ Webhook errors (with status codes)
- 🔍 Connection status

Check the Console tab to monitor these logs in real-time.

## Files

- `main.py` - Main bot code with event handlers
- `keep_alive.py` - Flask server for maintaining uptime
- `README.md` - This file
- `replit.md` - Project documentation and architecture

## Language

The bot currently sends messages in Serbian/Bosnian. To change the language, edit the message format in `main.py` line 41.

---

**Status**: ✅ Bot is running and ready to track member leaves!
