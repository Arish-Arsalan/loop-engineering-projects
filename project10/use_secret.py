#!/usr/bin/env python3
"""
use_secret.py — Project 10: Secrets Drill

Simulates a script that needs an API key to do real work. Run it as
a normal local script first (with .env present) — it works. Then
simulate what happens the moment this same code runs somewhere that
never had your .env file to begin with — a Routine, a GitHub Action,
a teammate's fresh clone.

This is not a bug to fix in this file. This file is doing the right
thing (reading from the environment, never hardcoding a key). The
lesson is entirely about WHERE the key comes from in each environment.
"""

import os
import sys

try:
    from dotenv import load_dotenv
    load_dotenv()  # reads .env into os.environ, if a .env file exists locally
except ImportError:
    print("(python-dotenv not installed — that's fine for the cloud-clone")
    print(" simulation below, since a real cloud runner wouldn't load a")
    print(" .env file anyway. Run: pip install python-dotenv to test the")
    print(" 'it works locally' half of this drill.)\n")


def get_api_key():
    key = os.environ.get("DEMO_API_KEY")
    if not key:
        print("ERROR: DEMO_API_KEY is not set in this environment.")
        print("This script cannot do real work without it.")
        sys.exit(1)
    return key


def main():
    key = get_api_key()
    masked = key[:4] + "..." + key[-2:] if len(key) > 6 else "***"
    print(f"Loaded DEMO_API_KEY successfully: {masked}")
    print("(In a real script, this is where an actual API call would happen.)")


if __name__ == "__main__":
    main()