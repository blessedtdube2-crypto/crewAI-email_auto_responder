"""
Mock crew for testing without API calls
"""
class MockCrew:
    def __init__(self):
        self.verbose = True
    
    def kickoff(self, inputs=None):
        print("🤖 Mock Crew: Processing emails...")
        
        emails = inputs.get('emails', [])
        print(f"   Processing {len(emails)} emails...")
        
        # Return mock analysis
        mock_result = {
            "analysis": [
                {
                    "email_id": email.id,
                    "priority": "high",
                    "category": "business_inquiry", 
                    "needs_immediate_response": True,
                    "suggested_approach": f"Respond to {getattr(email, 'sender', 'unknown')}"
                } for email in emails
            ]
        }
        
        print("✅ Mock Crew: Email analysis complete!")
        return mock_result

def create_mock_crew():
    return MockCrew()
