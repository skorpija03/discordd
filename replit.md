# Discord Member Leave Tracker Bot

## Overview
A Discord bot that monitors when members leave your Discord server and sends formatted webhook notifications. The bot runs 24/7 using a keep-alive Flask server.

## Purpose
This bot helps server administrators track member departures by automatically posting notifications to a designated Discord channel via webhook when someone leaves the "Nova Kuca Online Gaming Community" server.

## Recent Changes (October 19, 2025)
- Initial project setup
- Installed discord.py, requests, and flask dependencies
- Created main.py with member leave tracking functionality
- Created keep_alive.py for maintaining bot uptime
- Fixed environment variable handling (now uses proper env var names instead of hardcoded values)
- Added error handling and logging for webhook messages

## Project Architecture

### Files
- `main.py`: Main Discord bot file with event handlers
  - Monitors `on_member_remove` event
  - Sends webhook notifications when members leave
  - Validates environment variables on startup
  
- `keep_alive.py`: Flask web server for bot uptime
  - Runs on port 5000
  - Keeps bot alive when hosted on platforms like Replit
  - Provides health check endpoint at root route

### Dependencies
- discord.py: Discord bot library
- requests: HTTP library for webhook calls
- flask: Web framework for keep-alive server

## Environment Variables Required

You need to configure these secrets in your Replit environment:

1. **DISCORD_TOKEN**: Your Discord bot token (get from Discord Developer Portal)
2. **SERVER_ID**: The ID of your Discord server to monitor (numeric)
3. **WEBHOOK_URL**: Discord webhook URL for sending notifications

## Bot Features
- ✅ Monitors member leave events
- ✅ Sends webhook notifications with custom message
- ✅ Validates all required configuration on startup
- ✅ Error handling for webhook failures
- ✅ Console logging for debugging
- ✅ Keep-alive server for continuous operation

## User Preferences
- Messages in Serbian/Bosnian language
- Server name: "Nova Kuca Online Gaming Community"

## How It Works
1. Bot connects to Discord with privileged member intents
2. Flask server starts on port 5000 to keep bot alive
3. When a member leaves the monitored server, the bot:
   - Detects the leave event
   - Formats a message with member details
   - Sends the message via webhook
   - Logs the action to console
