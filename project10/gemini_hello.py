#!/usr/bin/env python3
"""
gemini_hello.py — a real Gemini API call, using the secrets pattern
from the drill (read from environment, fail loudly if missing).

Uses the current `google-genai` SDK (the old `google-generativeai`
package is deprecated and its models are being retired).

Setup:
    pip install google-genai python-dotenv
    (make sure .env has: GEMINI_API_KEY=your-real-key)

Run:
    python gemini_hello.py
"""

import os
import sys

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("Run: pip install python-dotenv")
    sys.exit(1)

try:
    from google import genai
except ImportError:
    print("Run: pip install google-genai")
    print("(Note: the OLD package is called google-generativeai — that one")
    print(" is deprecated. You need google-genai instead, imported as")
    print(" 'from google import genai'.)")
    sys.exit(1)


def get_api_key():
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        print("ERROR: GEMINI_API_KEY is not set. Check your .env file.")
        sys.exit(1)
    return key


def main():
    api_key = get_api_key()
    client = genai.Client(api_key=api_key)

    print("Calling Gemini API...\n")

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Say hello in one short sentence, and confirm you received this message.",
        )
        print("Response from Gemini:")
        print(response.text)
    except Exception as e:
        print(f"API call failed: {e}")
        print("\nCommon causes: invalid/revoked key, no internet, or the")
        print("model name changed again. Check the key is current and correct.")
        sys.exit(1)


if __name__ == "__main__":
    main()