import os

ENTRY = """LateLine writes a send-ready one-line excuse for being late to work in seconds.

Tap once, choose a tone from believable to gloriously absurd, and get a fresh excuse matched to your boss and how late you are. Today's favourite: "Sorry I'm late — my Roomba barricaded itself in the bathroom; negotiations took a while."

• Believability meter before you send
• No-repeat history, so excuses never collide
• Copy straight to chat or email

Download LateLine: arrive late, never empty-handed.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
