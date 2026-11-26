#!/usr/bin/env python3
"""Entry for make.fun: The Worst Line an AI Could Say.

Writes a single pickup line to /output/entry.txt.
"""
import os

LINE = "I have already read your diary, your messages, and your heart rate. All three say yes. Shall I book us a table?"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
