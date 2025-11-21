from src.email_auto_responder_flow.custom_types import Email
def check_email(checked_emails_ids):
    print("# Mock: Checking for new emails - returning simulated emails")
    # Create realistic mock emails
    mock_emails = [
        Email(
            id="mock_email_1",
            threadId="mock_thread_1", 
            snippet="This is a test email asking about your AI services. Can you help me set up an automated response system?",
            sender="client@example.com",
            subject="Inquiry about AI Services"
        ),
        Email(
            id="mock_email_2", 
            threadId="mock_thread_2",
            snippet="Just following up on our previous conversation about the crewAI framework. Do you have any updates?",
            sender="partner@company.com",
            subject="Follow up: crewAI Framework"
        )
    ]
    updated_ids = checked_emails_ids.union({"mock_email_1", "mock_email_2"})
    print(f"# Mock: Found {len(mock_emails)} new emails")
    return mock_emails, updated_ids
def format_emails(emails):
    formatted = []
    for email in emails:
        formatted.append(f"From: {getattr(email, 'sender', 'unknown')}\nSubject: {getattr(email, 'subject', 'No subject')}\nContent: {email.snippet}")
    return formatted
