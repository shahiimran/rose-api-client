#!/usr/bin/env python3
"""
Rose Chat Client — Rose-এর API দিয়ে চ্যাট করার ছোট্ট ক্লায়েন্ট।

Rose হলো Louris-এর নিজের তৈরি personal AI (Rose-Agent)।
এই client দিয়ে যে কেউ নিজের ফোন/কম্পিউটার থেকে Rose-এর সাথে
চ্যাট করতে পারবে — শুধু লাগবে:
  1. একটা Rose server-এর ঠিকানা (URL)
  2. Louris-এর দেওয়া একটা API key (rose- দিয়ে শুরু হয়)

চালাও:  python3 rose_chat.py
কোনো extra library লাগে না — শুধু Python 3।
"""

import json
import urllib.request
import urllib.error

DEFAULT_URL = "http://127.0.0.1:8000"


def ask(prompt, default=""):
    text = input(prompt).strip()
    return text or default


def chat(base_url, api_key, session_id, message):
    """POST /api/v1/chat — Rose-এর আসল API endpoint।"""
    body = json.dumps({"message": message, "session_id": session_id}).encode()
    req = urllib.request.Request(
        base_url.rstrip("/") + "/api/v1/chat",
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            # Rose owner key অথবা scoped API key — দুটোই এই header-এ যায়
            "X-Owner-Key": api_key,
        },
    )
    with urllib.request.urlopen(req, timeout=120) as res:
        return json.loads(res.read().decode())


def main():
    print("=" * 52)
    print("  🌹 Rose Chat Client")
    print("  Rose-Agent API দিয়ে চ্যাট — by Louris")
    print("=" * 52)
    base_url = ask(f"\nRose server URL [{DEFAULT_URL}]: ", DEFAULT_URL)
    api_key = ask("তোমার Rose API key (rose-...): ")
    if not api_key:
        print("API key ছাড়া Rose উত্তর দেবে না। Louris-এর কাছ থেকে key নাও।")
        return

    session_id = "client-" + str(abs(hash(api_key)) % 100000)
    print("\nConnected! লিখে Enter দাও। বের হতে: /quit\n")

    while True:
        try:
            message = input("তুমি: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not message:
            continue
        if message.lower() in ("/quit", "/exit"):
            break
        try:
            data = chat(base_url, api_key, session_id, message)
            print("Rose:", data.get("reply", "(কোনো উত্তর নেই)"))
        except urllib.error.HTTPError as e:
            if e.code == 401:
                print("❌ Key ভুল বা মেয়াদ শেষ। Louris-এর কাছ থেকে নতুন key নাও।")
            else:
                print(f"❌ Server error {e.code} — একটু পরে আবার চেষ্টা করো।")
        except Exception:
            print("❌ Server-এ পৌঁছানো যাচ্ছে না। URL ঠিক আছে তো? Rose চালু আছে তো?")
        print()


if __name__ == "__main__":
    main()
