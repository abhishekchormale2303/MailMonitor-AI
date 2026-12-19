
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def get_gmail_service():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json", SCOPES
        )

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def fetch_recent_emails(max_results=10):
    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        q="{internship job interview recruitment application career}",
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])
    email_records = []

    for message in messages:
        details = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=["Subject", "From", "Date"]
        ).execute()

        headers = details.get("payload", {}).get("headers", [])

        email_data = {
            "gmail_id": message["id"],
            "subject": "",
            "sender": "",
            "received_date": "",
            "snippet": details.get("snippet", "")
        }

        for header in headers:
            name = header["name"].lower()

            if name == "subject":
                email_data["subject"] = header["value"]
            elif name == "from":
                email_data["sender"] = header["value"]
            elif name == "date":
                email_data["received_date"] = header["value"]

        email_records.append(email_data)

    return email_records
