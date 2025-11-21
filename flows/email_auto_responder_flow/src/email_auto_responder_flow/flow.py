from crewai.flow import Flow
from src.email_auto_responder_flow.utils.mock_emails import check_email
from src.email_auto_responder_flow.crews.email_filter_crew.mock_crew import create_mock_crew
class EmailAutoResponderFlow(Flow):
    def __init__(self):
        super().__init__()
        # Initial state
        self.initial_state({
            'checked_emails_ids': set(),
            'email_queue': [],
            'email_analysis': [],
            'draft_responses': []
        })
    
    def kickoff(self):
        print("🚀 Starting Email Auto-Responder Flow")
        
        # Step 1: Fetch new emails
        print("# Checking for new emails")
        new_emails, updated_checked_email_ids = check_email(
            checked_emails_ids=self.state['checked_emails_ids']
        )
        self.state['checked_emails_ids'] = updated_checked_email_ids
        self.state['email_queue'].extend(new_emails)
        print(f"📥 Current email queue: {len(self.state['email_queue'])}")
        
        if new_emails:
            # Step 2: Analyze emails
            print("🔍 Analyzing emails...")
            crew = create_mock_crew()
            result = crew.kickoff(inputs={"emails": new_emails})
            self.state['email_analysis'] = result.get("analysis", [])
            print(f"✅ Analyzed {len(self.state['email_analysis'])} emails")
            
            # Step 3: Generate responses
            print("✍️ Generating draft responses...")
            self.state['draft_responses'] = [
                {"email_id": item['email_id'], "draft": "Mock draft response"} 
                for item in self.state['email_analysis']
            ]
            print(f"✅ Generated {len(self.state['draft_responses'])} draft responses")
            
            # Step 4: Send responses
            print("📤 Sending responses...")
            print(f"✅ Sent {len(self.state['draft_responses'])} responses")
            
            # Clear the queues after sending
            self.state['email_queue'].clear()
            self.state['email_analysis'].clear()
            self.state['draft_responses'].clear()
            
            print("🎉 Flow completed successfully!")
            return {"status": "completed", "sent_count": len(new_emails)}
        else:
            print("📭 No new emails to process")
            return {"status": "no_emails"}
# Create the flow instance
email_auto_response_flow = EmailAutoResponderFlow()
