#(©)t.me/Ahjin_Sprt
# ======================================================================
#                          BOT CONFIGURATION
#   Edit sections 1-3 only. You don't need to touch anything below them.
#
#   WARNING: this file holds bot tokens and database passwords.
#   Keep the repository PRIVATE.
# ======================================================================

import os
import logging
from logging.handlers import RotatingFileHandler


# ======================================================================
# 1. TELEGRAM APP + OWNER  (same for every bot)
# ======================================================================

APP_ID = 14298205                  # from my.telegram.org
API_HASH = "28df6d84da76d8606bf5f0e71ecfb62c"

OWNER_ID = 1458235021

# Admins can create links, broadcast AND run code on your server (/eval).
# Remove any ID you don't recognise. The owner is added automatically.
ADMINS = [
    5976081364,
    1737646273,
]


# ======================================================================
# 2. DEFAULTS  (used by every bot, unless that bot sets its own)
# ======================================================================

# Database channel where files are stored. Every bot must be admin in it.
CHANNEL_ID = -1001755253960

# Users must join all of these. Add or remove lines freely. [] = disabled.
FORCE_SUB_CHANNELS = [
    -1001833258305,
    -1001652563648,
    -1001868733003,
    -1001578726220,
]

# Placeholders: {first} {last} {username} {mention} {id}
START_MESSAGE = "<b>Hello {first}\nI store private files for @NAKFLIXTV1.</b>"

# Placeholders: {mention} {channels}
FORCE_SUB_MESSAGE = (
    "<b>Hello👋 {mention}</b>\n\n"
    "⚠️ You have <b>not subscribed</b> to the following required channel(s):\n\n"
    "{channels}\n\n"
    "Please join them and press <b>♻️ Try Again ♻️</b> to continue. 👇"
)

# Caption for documents. None = keep the original caption.
CUSTOM_CAPTION = "➥ 𝗩𝗜𝗦𝗜𝗧 & 𝗝𝗢𝗜𝗡 👉 @NAKFLIXTV1"

PROTECT_CONTENT = False            # True = users can't forward files
DISABLE_CHANNEL_BUTTON = False     # True = no share button on channel posts


# ======================================================================
# 3. YOUR BOTS  (one block per bot, as many as you need)
# ======================================================================
# Required:  name, token, database_url, database_name
# Optional:  channel_id, force_sub_channels, start_message, custom_caption
#            (leave an optional line out to use the default from section 2)
#
# Copy this to add a bot:
#
#    {
#        "name": "Bot12",
#        "token": "123456:ABC...",
#        "database_url": "mongodb+srv://user:password@cluster/...",
#        "database_name": "mybot12",
#        "channel_id": -1001111111111,
#        "force_sub_channels": [-1002222222222, -1003333333333],
#    },
#
# To switch a bot off, put # in front of each line of its block.
# Changing a bot's channel_id breaks the links it has already shared.

BOTS = [
    {
        "name": "Bot3",
        "token": "7930935732:AAEUqCuh-JQ7RSBXePptZgiMUb5UiDLv0Yc",
        "database_url": "mongodb+srv://nakflixtvbot:alpha3720@nakflixlink7bot.68n4z.mongodb.net/?retryWrites=true&w=majority",
        "database_name": "nakflixlink7bot",
    },

    {
        "name": "Bot9",
        "token": "8144768594:AAHiorWf8mJNiOM6wqPI2nouDutol3dG0Ro",
        "database_url": "mongodb+srv://kidderdeafricano:alpha3720@nakflixlink2bot.h4idt.mongodb.net/?retryWrites=true&w=majority",
        "database_name": "nakflixlink2bot",
    },

    {
        "name": "Bot4",
        "token": "9268935827:AAGxz6DcPJCgsNSxXAX_dK15PaGwaU9250k",
        "database_url": "mongodb+srv://viko:alpha3720@nakflixlink4bot.lnrea.mongodb.net/?retryWrites=true&w=majority",
        "database_name": "nakflixlink41bot",
    },

    {
        "name": "Bot5",
        "token": "8137071088:AAEPFwYhBGodKVTPbBAdfRcw9MoWFq3H55E",
        "database_url": "mongodb+srv://kidderke8:alpha3720@nakflixlink1bot.u6zva.mongodb.net/?retryWrites=true&w=majority",
        "database_name": "nakflixlink1bot",
    },

    {
        "name": "Bot6",
        "token": "7646074842:AAHQrsjjkzxtjX32DrQ6WKa6RXmMhcXgaY4",
        "database_url": "mongodb+srv://bakflixbotestbot:alpha3720@nakflixlink5bot.h7n7u.mongodb.net/?retryWrites=true&w=majority",
        "database_name": "nakflixlink5bot",
    },
]


# ======================================================================
#            INTERNAL CODE - no need to edit below this line
# ======================================================================

# Set automatically by Railway/Heroku
PORT = int(os.environ.get("PORT", "8080"))
TG_BOT_WORKERS = 4

BOT_STATS_TEXT = "<b>BOT UPTIME</b>\n{uptime}"
USER_REPLY_TEXT = "❌Send your request here 👉<a href='https://t.me/nakflix_bot?start='>@NAKFLIX_BOT</a>🤏"

ADMINS.append(OWNER_ID)

LOG_FILE_NAME = "logs.txt"

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s - %(levelname)s] - %(name)s - %(message)s",
    datefmt='%d-%b-%y %H:%M:%S',
    handlers=[
        RotatingFileHandler(
            LOG_FILE_NAME,
            maxBytes=50000000,
            backupCount=10
        ),
        logging.StreamHandler()
    ]
)
logging.getLogger("pyrogram").setLevel(logging.WARNING)


def LOGGER(name: str) -> logging.Logger:
    return logging.getLogger(name)


def _prepare_bots():
    if not BOTS:
        raise ValueError("config.py: BOTS is empty, add at least one bot.")
    defaults = {
        "channel_id": CHANNEL_ID,
        "force_sub_channels": FORCE_SUB_CHANNELS,
        "start_message": START_MESSAGE,
        "custom_caption": CUSTOM_CAPTION,
    }
    required = ("name", "token", "database_url", "database_name")
    names, tokens, prepared = set(), set(), []
    for number, bot in enumerate(BOTS, start=1):
        label = bot.get("name") or f"bot #{number}"
        missing = [key for key in required if not bot.get(key)]
        if missing:
            raise ValueError(f"config.py: {label} is missing: {', '.join(missing)}")
        unknown = set(bot) - set(required) - set(defaults)
        if unknown:
            raise ValueError(f"config.py: {label} has unknown setting(s): {', '.join(sorted(unknown))}")
        if bot["name"] in names:
            raise ValueError(f"config.py: two bots are named {label}")
        if bot["token"] in tokens:
            raise ValueError(f"config.py: {label} reuses another bot's token")
        names.add(bot["name"])
        tokens.add(bot["token"])
        prepared.append({**defaults, **bot})
    return prepared


BOTS = _prepare_bots()
