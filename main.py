import os
from dotenv import load_dotenv

from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
from agents.run import RunConfig
import asyncio
from tools import get_career_roadmap

load_dotenv()
# Load environment variables
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is not set.")
# Initialize OpenAI client
external_client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url = "https://generativelanguage.googleapis.com/v1beta/openai/",

)
model=OpenAIChatCompletionsModel(
    openai_client=external_client,
    model="gemini-2.5-flash",  # Example model, replace with actual model if needed
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)
# CareerAgent: suggests career options

career_agent = Agent(
    name="CareerAgent",
    instructions="Suggest career paths based on user interests calling get_career_roadmap().",
    tools=[get_career_roadmap]
)

# SkillAgent: shows skill roadmap
skill_agent = Agent(
    name="SkillAgent",
    instructions="For chosen career field, call get_career_roadmap() and explain required skills.",
    tools=[get_career_roadmap]
)

# JobAgent: lists real-world job roles
job_agent = Agent(
    name="JobAgent",
    instructions="List relevant job titles, responsibilities, and examples."

)

# Triage agent that decides which specialist agent to hand off tasks to
triage_agent = Agent(
    name="Triage Agent",
    instructions="""If user mentions a domain (like cybersecurity), infer intent:
- If user shows interest in career options → hand off to career_agent
- If user is asking about required skills → hand off to skill_agent
- If user is curious about job roles → hand off to job_agent
If unclear, ask follow-up questions for clarification.
""" ,
    handoffs=[career_agent, job_agent, skill_agent]
)

async def main():
    print("\U0001F393 Welcome to the Career Mentor Agent!\n")
    while True:
        user_input = input("What career are you interested in? (type 'exit' to quit):\nExamples: 'data science', 'cybersecurity', 'UI/UX design'\n> ")
        if user_input.lower() in ["exit", "quit"]:
            print("Thank you and best wishes for your career journey! 🎓")
            break

        result = await Runner.run(triage_agent, input=user_input, run_config=config)
        print(result.final_output)

        # If agent asks a follow-up question, get the user's clarification
        follow_up = input("If the agent asked a question, please answer here (or type 'skip'): ")
        if follow_up.lower() not in ["skip", "exit", "quit"]:
            follow_result = await Runner.run(triage_agent, input=follow_up, run_config=config)
            print(follow_result.final_output)

if __name__ == "__main__":
    asyncio.run(main())