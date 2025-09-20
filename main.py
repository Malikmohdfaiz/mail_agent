from services.gmail_service import send_email, get_unread_emails, mark_as_read
from agents.composer_agent import compose_email
from agents.inbox_agent import analyze_email

def compose_email_flow():
    to = input("To: ")
    message = input("What do you want to say? ")

    email_json = compose_email(message, to)

    print("\n--- Draft ---")
    print(f"Subject: {email_json['subject']}")
    print(f"Body: {email_json['body']}")

    send = input("Send? (y/n): ").lower()
    if send == 'y':
        send_email(to, email_json['subject'], email_json['body'])
        print("Email sent successfully!\n")
    else:
        print("Email discarded.\n")


def process_unread_emails_flow():
    emails = get_unread_emails()
    if not emails:
        print("No unread emails found.\n")
        return

    for email in emails:
        print(f"\n--- Email ---")
        print(f"From: {email.get('from','Unknown')}")
        print(f"Subject: {email['subject']}")
        print(f"Body: {email['body'][:100]}...")  # preview

        analysis = analyze_email(email)
        print("\n--- LLM Analysis ---")
        print(f"Subject: {analysis.get('subject','')}")
        print(f"Summary: {analysis.get('body_summary','')}\n")

        # Mark as read
        mark_as_read(email['id'])


def run():
    while True:
        print("1) Compose new email")
        print("2) Process unread emails")
        print("3) Exit")
        choice = input("Select: ")

        if choice == "1":
            compose_email_flow()
        elif choice == "2":
            process_unread_emails_flow()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    run()
