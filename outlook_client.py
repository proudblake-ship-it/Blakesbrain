"""
Microsoft Graph API client for Outlook.
Auth: device code flow via MSAL — run `python3 outlook_client.py --auth` once to authenticate.
Token is cached in .outlook_token_cache.json and refreshed automatically.
"""

import os
import json
import argparse
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("MICROSOFT_CLIENT_ID")
TENANT_ID = os.getenv("MICROSOFT_TENANT_ID")
CACHE_FILE = Path(__file__).parent / ".outlook_token_cache.json"
GRAPH_BASE = "https://graph.microsoft.com/v1.0"

SCOPES = [
    "Mail.Read",
    "Mail.ReadWrite",
    "Mail.Send",
    "offline_access",
]


def _get_app():
    import msal
    cache = msal.SerializableTokenCache()
    if CACHE_FILE.exists():
        cache.deserialize(CACHE_FILE.read_text())

    app = msal.PublicClientApplication(
        CLIENT_ID,
        authority=f"https://login.microsoftonline.com/{TENANT_ID}",
        token_cache=cache,
    )
    return app, cache


def _save_cache(cache):
    if cache.has_state_changed:
        CACHE_FILE.write_text(cache.serialize())


def get_token():
    if not CLIENT_ID or CLIENT_ID == "TODO":
        return None

    app, cache = _get_app()
    accounts = app.get_accounts()

    if accounts:
        result = app.acquire_token_silent(SCOPES, account=accounts[0])
        _save_cache(cache)
        if result and "access_token" in result:
            return result["access_token"]

    return None


def authenticate():
    """Run once to authenticate via device code flow."""
    if not CLIENT_ID or CLIENT_ID == "TODO":
        print("ERROR: MICROSOFT_CLIENT_ID not set in .env")
        print("Set up an Azure App Registration first — see README-ADVANCED.md")
        return

    app, cache = _get_app()
    flow = app.initiate_device_flow(scopes=SCOPES)

    if "user_code" not in flow:
        print("Failed to create device flow:", flow)
        return

    print("\n" + "=" * 60)
    print(f"Go to: {flow['verification_uri']}")
    print(f"Enter code: {flow['user_code']}")
    print("=" * 60 + "\n")

    result = app.acquire_token_by_device_flow(flow)
    _save_cache(cache)

    if "access_token" in result:
        print("Authenticated successfully.")
    else:
        print("Auth failed:", result.get("error_description"))


def _headers() -> dict:
    token = get_token()
    if not token:
        return {}
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}


def is_configured() -> bool:
    return bool(CLIENT_ID and CLIENT_ID != "TODO" and CACHE_FILE.exists())


def get_inbox(limit: int = 10) -> list[dict]:
    """Return unread emails from inbox."""
    h = _headers()
    if not h:
        return []

    r = requests.get(
        f"{GRAPH_BASE}/me/mailFolders/inbox/messages",
        headers=h,
        params={
            "$top": limit,
            "$orderby": "receivedDateTime desc",
            "$select": "subject,sender,receivedDateTime,bodyPreview,isRead,id,webLink",
            "$filter": "isRead eq false",
        },
        timeout=15,
    )
    if r.status_code != 200:
        return []
    return r.json().get("value", [])


def get_email(message_id: str) -> dict:
    """Read full email body."""
    h = _headers()
    if not h:
        return {}

    r = requests.get(
        f"{GRAPH_BASE}/me/messages/{message_id}",
        headers=h,
        params={"$select": "subject,sender,toRecipients,ccRecipients,body,receivedDateTime"},
        timeout=15,
    )
    return r.json() if r.status_code == 200 else {}


def create_draft(to: str, subject: str, body: str, cc: str = "") -> dict:
    """Save an email as a draft in Outlook."""
    h = _headers()
    if not h:
        return {"error": "Not authenticated"}

    payload = {
        "subject": subject,
        "body": {"contentType": "Text", "content": body},
        "toRecipients": [{"emailAddress": {"address": addr.strip()}} for addr in to.split(",")],
    }
    if cc:
        payload["ccRecipients"] = [
            {"emailAddress": {"address": addr.strip()}} for addr in cc.split(",")
        ]

    r = requests.post(
        f"{GRAPH_BASE}/me/messages",
        headers=h,
        json=payload,
        timeout=15,
    )
    return r.json() if r.status_code == 201 else {"error": r.text}


def send_email(to: str, subject: str, body: str, cc: str = "") -> bool:
    """Send an email directly."""
    h = _headers()
    if not h:
        return False

    payload = {
        "message": {
            "subject": subject,
            "body": {"contentType": "Text", "content": body},
            "toRecipients": [{"emailAddress": {"address": addr.strip()}} for addr in to.split(",")],
        },
        "saveToSentItems": True,
    }
    if cc:
        payload["message"]["ccRecipients"] = [
            {"emailAddress": {"address": addr.strip()}} for addr in cc.split(",")
        ]

    r = requests.post(
        f"{GRAPH_BASE}/me/sendMail",
        headers=h,
        json=payload,
        timeout=15,
    )
    return r.status_code == 202


def format_inbox_summary(emails: list[dict]) -> str:
    if not emails:
        return "Inbox is clear."
    lines = [f"Unread emails ({len(emails)}):"]
    for i, e in enumerate(emails, 1):
        sender = e.get("sender", {}).get("emailAddress", {}).get("name", "Unknown")
        subject = e.get("subject") or "(no subject)"
        preview = e.get("bodyPreview", "")[:80].replace("\r\n", " ").replace("\n", " ")
        lines.append(f"{i}. {sender} — {subject}\n   {preview}")
    return "\n\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--auth", action="store_true", help="Authenticate via device code flow")
    parser.add_argument("--inbox", action="store_true", help="Print unread emails")
    args = parser.parse_args()

    if args.auth:
        authenticate()
    elif args.inbox:
        emails = get_inbox()
        print(format_inbox_summary(emails))
    else:
        parser.print_help()
