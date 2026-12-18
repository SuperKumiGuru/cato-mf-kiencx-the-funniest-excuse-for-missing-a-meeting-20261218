#!/usr/bin/env python3
"""Funniest excuse for missing a meeting: deadpan confession personifying the calendar as an accomplice."""

import os

excuse = "I have a confession: I saw the meeting invite and told my calendar to pretend it never happened."

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(excuse + "\n")
