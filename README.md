🤙 # Bro Discord Bot 🏄

A Discord bot with major bro vibes that helps your server members find answers to any problems or questions they have. This bot sounds like a surfer dude/frat brother and can search the web in real-time to find solutions!

## Features

✅ **Bro Vibes Personality** - Speaks like a surfer dude/frat brother  
✅ **Real-time Web Search** - Finds answers to any question instantly  
✅ **Help System** - Easy-to-use commands and mentions  
✅ **Problem Solving** - Helps with troubleshooting and how-to questions  
✅ **Emoji Support** - Packed with emojis for that extra vibe 🤙

## Setup Instructions

### Prerequisites
- Python 3.8+
- A Discord server where you can add bots
- A Discord bot token (create one at [Discord Developer Portal](https://discord.com/developers/applications))

### Installation

1. **Clone or download this bot**
   ```bash
   git clone <repo-url>
   cd bro-discord-bot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your bot token**
   - Copy `.env.example` to `.env`
   - Open `.env` and paste your Discord bot token:
   ```
   DISCORD_TOKEN=your_actual_token_here
   ```

4. **Run the bot**
   ```bash
   python main.py
   ```

### Getting Your Bot Token

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" tab and click "Add Bot"
4. Under TOKEN, click "Copy" to copy your token
5. Paste it in your `.env` file

### Adding Bot to Your Server

1. In Developer Portal, go to OAuth2 → URL Generator
2. Select scopes: `bot`
3. Select permissions: 
   - Send Messages
   - Read Messages/View Channels
   - Mention @everyone, @here, and @all (optional)
4. Copy the generated URL and open it in your browser
5. Select your server and authorize!

## How to Use

### Asking the Bot for Help

Just mention the bot with your question:

```
@Bro Bot how do I fix a Python error?
@Bro Bot what's the best pizza topping?
@Bro Bot how do I learn JavaScript?
```

The bot will search the internet and give you an answer!

### Commands

- `!help` - Shows all commands and how to use the bot
- `!ping` - Check if the bot is online
- `@BroBot <question>` - Ask a question (no command needed!)

## Response Examples

**Greeting:**
> Yooo bro! What's good? 🤙

**Searching:**
> Yo lemme look that up for ya real quick, bro! 🔍

**Found Answer:**
> YO! Found it bro! Check this out: 🔥
> Python TypeError occurs when... [answer here]

**Not Found:**
> Ahh bro, that's gnarly! I couldn't find anything on that one. Try asking something else? 😅

## File Structure

```
bro-discord-bot/
├── main.py              # Main bot file with command handlers
├── search_helper.py     # Search functionality and web API calls
├── bro_responses.py     # All the bro-themed response texts
├── requirements.txt     # Python dependencies
├── .env.example         # Template for environment variables
└── README.md           # This file
```

## Customization

### Change Bot Personality

Edit `bro_responses.py` to customize:
- Greeting messages
- Help responses
- Success/error messages
- Any text the bot says!

### Add More Commands

Add new commands in `main.py`:
```python
@bot.command(name="mycommand")
async def my_command(ctx):
    await ctx.send("Your response here!")
```

### Improve Search

Modify `search_helper.py` to:
- Use different search APIs
- Add Stack Overflow specific searches
- Filter results differently

## Troubleshooting

### Bot won't start
- Check that your bot token is correct in `.env`
- Make sure all dependencies are installed: `pip install -r requirements.txt`

### Bot doesn't respond
- Make sure the bot has permission to send messages in the channel
- Check that you're mentioning the bot correctly
- Bot won't respond to its own messages (that's intentional!)

### Search not working
- Check your internet connection
- Try a simpler search query
- DuckDuckGo API might be temporarily down

## Dependencies

- **discord.py** - Discord bot framework
- **aiohttp** - Async HTTP for web requests
- **requests** - HTTP library
- **python-dotenv** - Environment variable management

## Future Improvements

🚀 Possible additions:
- Advanced formatting for search results
- Integration with specific APIs (Stack Overflow, Wikipedia, etc.)
- Caching frequently asked questions
- User reputation system
- Custom commands per server
- Voice chat support

## License

Feel free to use this bot however you want, bro! 🤙

## Support

Got issues? Try:
1. Check the troubleshooting section above
2. Make sure Discord bot has proper permissions
3. Verify your token is correct
4. Check bot console for error messages

---

Made with 🤙 and bro vibes! Keep it radical! 🏄‍♂️🌊