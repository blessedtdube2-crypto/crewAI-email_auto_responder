import os
from dotenv import load_dotenv
# Load environment variables
load_dotenv()
from src.email_auto_responder_flow.flow import email_auto_response_flow
def kickoff():
    result = email_auto_response_flow.kickoff()
    print(f"Final result: {result}")
if __name__ == "__main__":
    kickoff()
