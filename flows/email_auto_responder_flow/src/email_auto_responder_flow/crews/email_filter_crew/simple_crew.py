from crewai import Agent, Task, Crew
from src.email_auto_responder_flow.utils.custom_llm import get_openrouter_llm

def create_email_filter_crew():
    """Create a simple email filter crew without complex configuration"""
    
    # Create the agent
    email_filter_agent = Agent(
        role="Email Filter Agent",
        goal="Filter and categorize incoming emails based on their content and urgency",
        backstory="You are an AI assistant specialized in email management.",
        llm=get_openrouter_llm(),
        verbose=True
    )
    
    # Create the task
    filter_emails_task = Task(
        description="Analyze the provided emails and categorize them. For each email, provide: 1. Priority level 2. Category 3. Whether it needs immediate response 4. Suggested response approach",
        expected_output="A categorized list of emails with priority levels and response recommendations",
        agent=email_filter_agent,
        verbose=True
    )
    
    # Create the crew
    crew = Crew(
        agents=[email_filter_agent],
        tasks=[filter_emails_task],
        verbose=True
    )
    
    return crew

# For direct testing
# For direct testing
if __name__ == "__main__":
    crew = create_email_filter_crew()
    print("Crew created successfully!")
