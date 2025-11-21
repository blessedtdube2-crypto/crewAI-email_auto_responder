from crewai import Agent, Task, Crew
from crewai.project import CrewBase, agent, task
from src.email_auto_responder_flow.utils.custom_llm import get_openrouter_llm

@CrewBase
class EmailFilterCrew():
    """Email Filter crew"""
    
    @agent
    def email_filter_agent(self):
        return Agent(
            role="Email Filter Agent",
            goal="Filter and categorize incoming emails based on their content and urgency",
            backstory="You are an AI assistant specialized in email management. Your task is to analyze incoming emails, determine their priority, categorize them, and identify which ones require immediate responses vs which can wait.",
            llm=get_openrouter_llm(),
            verbose=True
        )
    
    @task
    def filter_emails_task(self):
        return Task(
            description="Analyze the provided emails and categorize them based on content, urgency, and required response type. For each email, provide: 1. Priority level (high, medium, low) 2. Category (inquiry, follow-up, spam, etc.) 3. Whether it needs an immediate response 4. Suggested response approach",
            expected_output="A categorized list of emails with priority levels and response recommendations",
            agent=self.email_filter_agent(),
            verbose=True
        )
    
    def crew(self):
        """Creates the EmailFilter crew"""
        return Crew(
            agents=[self.email_filter_agent()],
            tasks=[self.filter_emails_task()],
            verbose=True
        )
