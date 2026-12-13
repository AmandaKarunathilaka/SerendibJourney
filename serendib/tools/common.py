from datetime import datetime
from zoneinfo import ZoneInfo

from agents import function_tool

@function_tool
def get_today() -> str:
    """Return today's date and weekday in Sri Lanka. Call this before reasoning about any travel dates."""
    now = datetime.now(ZoneInfo("Asia/Colombo"))
    return now.strftime("%A, %d %B %Y")