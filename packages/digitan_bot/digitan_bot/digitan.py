# SPDX-License-Identifier: MIT
# Copyright (c) 2025 Chua Hou

import os
import requests

def send_message(chat_id, text, token):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text
    }
    response = requests.post(url, json=payload)
    return response.json()

def main(args):
    chat_id = args["message"]["chat"]["id"]
    send_message(chat_id, "Hello!", os.environ["TG_API_KEY"])
