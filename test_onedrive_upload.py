"""
Test script: verify write access to OneDrive via Microsoft Graph API.

Usage:
    export ONEDRIVE_TOKEN="<your_bearer_token>"
    python test_onedrive_upload.py
"""

import os
import sys
import requests

TOKEN = os.environ.get("ONEDRIVE_TOKEN")
if not TOKEN:
    print("ERROR: Set the ONEDRIVE_TOKEN environment variable before running.")
    sys.exit(1)

headers = {"Authorization": f"Bearer {TOKEN}"}

response = requests.put(
    "https://graph.microsoft.com/v1.0/me/drive/root:/claude-test.txt:/content",
    headers={**headers, "Content-Type": "text/plain"},
    data=b"test",
)

print(response.status_code, response.json())

if response.status_code in (200, 201):
    print("SUCCESS: file written to OneDrive root as 'claude-test.txt'.")
else:
    print("FAILED: check token scopes (requires Files.ReadWrite or Files.ReadWrite.All).")
    sys.exit(1)
