from gmail_service import fetch_recent_emails

try:
    emails = fetch_recent_emails(max_results=10)

    print("\nGmail Fetch Successful!")
    print("Total emails found:", len(emails))

    for email in emails:
        print("\nSubject:", email["subject"])
        print("Sender:", email["sender"])
        print("Date:", email["received_date"])

except Exception as e:
    print("Error:", e) 