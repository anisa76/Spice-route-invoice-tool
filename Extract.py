import os
import glob
import json
import re
import urllib.request

# Gemini API - key ko GitHub me mat likhna, apne computer me env me rakhna
# Windows me run karne se pehle: set GEMINI_API_KEY=apni_key_yahan
# Mac me: export GEMINI_API_KEY=apni_key_yahan
API_KEY = os.environ.get("GEMINI_API_KEY", "")
MODEL = "gemini-2.0-flash"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"

def call_language_model(invoice_text):
    # Ye function asal me Gemini model ko call karta hai, regex se nahi kaatta
    prompt = """You are an invoice extraction model.
Return ONLY valid JSON, no markdown, no explanation, no extra text.
Use this exact schema:
{"invoice_number": "", "invoice_date": "", "vendor_name": "", "total_amount": 0.0, "currency": "", "line_items": [{"description": "", "quantity": 0, "unit_price": 0.0, "amount": 0.0}]}
If a value is missing, use "" for text and 0 for numbers.
Invoice text:
"""
