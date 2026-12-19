
from gmail_service import fetch_recent_emails
from ai_classifier import classify_email

emails = fetch_recent_emails(max_results=10)

print("Emails found:", len(emails))

for email in emails:
    print("\nSubject:", email["subject"])
    print("Snippet:", email["snippet"])

    print("\nSending this job-related email snippet to Gemini...")

    result = classify_email(
        email["subject"],
        email["snippet"]
    )

    print("\nAI Classification Result:")
    print(result)
