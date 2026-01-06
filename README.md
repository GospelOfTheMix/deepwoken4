
# DeepWoke Architect — Full Guide

This project is a public Discord bot + build rating AI for Deepwoken.

-------------------------------------------------
1. REQUIREMENTS
-------------------------------------------------
- Python 3.10+
- GitHub account
- Discord Developer Portal account
- Railway (or similar host)

-------------------------------------------------
2. LOCAL SETUP
-------------------------------------------------
1. Extract the ZIP
2. Install dependencies:
   pip install -r requirements.txt

3. Create a Discord bot:
   - Go to https://discord.com/developers/applications
   - Create Application → Bot
   - Copy Bot Token
   - Enable "Message Content Intent"

4. Set your token:
   - Create a .env file
   - Add:
     DISCORD_TOKEN=your_token_here

5. Run locally:
   python bot/bot.py

-------------------------------------------------
3. USING THE BOT
-------------------------------------------------
- Use /deepwoke slash command
- Select oath, weapon, mode, attunement
- Bot outputs:
  • Pre/Post shrine stats
  • Talents & mantras
  • Bell & race suggestions
  • Build rating (0–100)
  • Image export button

-------------------------------------------------
4. HOSTING PUBLICLY (RAILWAY)
-------------------------------------------------
1. Push project to GitHub
2. Go to https://railway.app
3. New Project → Deploy from GitHub
4. Add Environment Variable:
   DISCORD_TOKEN=your_token_here
5. Start command:
   python bot/bot.py

-------------------------------------------------
5. OPTIONAL WEBSITE API
-------------------------------------------------
Run:
uvicorn api.server:app --host 0.0.0.0 --port 8080

Endpoint:
/build?oath=&weapon=&mode=&attunement=

-------------------------------------------------
6. UPDATING THE META
-------------------------------------------------
Edit JSON files in /data
No Python changes required.

-------------------------------------------------
7. WHAT YOU OWN
-------------------------------------------------
✔ Full build engine
✔ AI build rating system
✔ Shrine optimizer
✔ Public Discord bot
✔ API-ready backend
✔ Image export
✔ Extendable forever
