# bot.py — hlavní běžící proces
import os
import asyncio
import json
from discord import Intents
from discord.ext import commands
from sheets import load_credentials, open_sheet
from daily_task import run_daily
from monthly_task import run_monthly
from utils import now_local
import pytz


DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
SPREADSHEET_ID = os.getenv('GOOGLE_SHEET_ID')
GOOGLE_CREDENTIALS_PATH = os.getenv('GOOGLE_CREDENTIALS_PATH', '/app/google-credentials.json')
CHANNEL_ID = int(os.getenv('DISCORD_C