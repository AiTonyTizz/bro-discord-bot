import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import search_helper
import bro_responses

# Load environment variables
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Set up bot intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# Create bot with command prefix
bot = commands.Bot(command_prefix="!", intents=intents)

# Initialize search helper
searcher = search_helper.SearchHelper()

@bot.event
async def on_ready():
    """Called when bot is ready"""
    print(f"✅ Bot logged in as {bot.user}")
    print(f"🤙 Bro vibes activated! Ready to help the homies!")
    # Set bot status
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="for problems to fix 🤙"
        )
    )

@bot.event
async def on_message(message):
    """
    Handle incoming messages
    - Ignore bot's own messages
    - Respond to mentions
    - Process commands
    """
    # Don't respond to ourselves
    if message.author == bot.user:
        return
    
    # Check if bot is mentioned
    if bot.user.mentioned_in(message):
        content = message.content.replace(f"<@{bot.user.id}>", "").strip()
        
        # If they just mentioned the bot without a question
        if not content:
            await message.reply(bro_responses.get_greetback(), mention_author=False)
            return
        
        # They're asking for help - search for info
        await handle_help_request(message, content)
        return
    
    # Process commands
    await bot.process_commands(message)

async def handle_help_request(message: discord.Message, query: str):
    """
    Handle user help requests by searching for information
    """
    # Empty query check
    if not query or len(query.strip()) < 2:
        await message.reply(
            bro_responses.get_empty_query_response(),
            mention_author=False
        )
        return
    
    # Show typing indicator and let them know we're searching
    async with message.channel.typing():
        intro = bro_responses.get_help_intro()
        await message.reply(intro, mention_author=False)
        
        # Search for information
        result = await searcher.search(query)
        
        if result:
            # Clean up the response
            cleaned_result = search_helper.SearchHelper.clean_response(result)
            
            # Create the response
            success_line = bro_responses.get_success_response()
            response = f"{success_line}\n\n{cleaned_result}"
            
            # Discord has a 2000 character limit
            if len(response) > 1900:
                response = response[:1900] + "...\n\n(check the web for the full answer, bro!)"
            
            await message.reply(response, mention_author=False)
        else:
            error_response = bro_responses.get_error_response()
            await message.reply(error_response, mention_author=False)

@bot.command(name="help")
async def help_command(ctx):
    """
    Display bot help and capabilities
    """
    help_text = f"""
🤙 **YO! Here's what your boy can do:** 🤙

**How to use me:**
Just mention me with your question! Like:
`@{bot.user.name} how do I fix a Python error?`
`@{bot.user.name} what's the capital of France?`
`@{bot.user.name} how do I make pasta?`

**Commands:**
`!help` - Shows this message
`!ping` - Check if I'm alive (I will be, bro)

**What I can help with:**
✅ General knowledge questions
✅ How-to guides and tutorials
✅ Problem solving and troubleshooting
✅ Facts and information
✅ And basically anything else, homie!

Just @ me with whatever you need and I'll search it up for ya! 🔍
    """
    await ctx.send(help_text)

@bot.command(name="ping")
async def ping(ctx):
    """
    Ping command to check if bot is alive
    """
    latency = round(bot.latency * 1000)
    response = f"Yo! I'm alive and vibing! 🤙 Ping: {latency}ms"
    await ctx.send(response)

# Error handler
@bot.event
async def on_command_error(ctx, error):
    """Handle command errors"""
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("Yo bro, I don't know that command! Try `!help` to see what I can do! 🤙")
    else:
        await ctx.send(f"Yooo something went wrong dude! {error} 😅")

# Run the bot
if __name__ == "__main__":
    try:
        bot.run(TOKEN)
    except ValueError:
        print("❌ Error: DISCORD_TOKEN not found in .env file!")
        print("Please set your token in the .env file")