
import os

from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# 1. Check API keys
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is missing")

if not os.getenv("SERPER_API_KEY"):
    raise ValueError("SERPER_API_KEY is missing")

# 2. Create search tool
search = SerperDevTool()

# 3. Create Researcher agent
researcher = Agent(
    role="Technology News Researcher",
    goal="Find today's top 3 important technology news stories.",
    backstory=(
        "You are an experienced technology journalist "
        "who researches reliable and recent technology news."
    ),
    tools=[search],
    verbose=True
)

# 4. Create Writer agent
writer = Agent(
    role="Technology Newsletter Writer",
    goal="Create a clear and engaging five-line newsletter.",
    backstory=(
        "You are a professional newsletter writer who "
        "converts research into short and useful news."
    ),
    verbose=True
)

# 5. Research task
find = Task(
    description=(
        "Search the internet for today's top 3 technology "
        "news stories. For each story, provide its headline, "
        "source URL, publication date and short summary."
    ),
    expected_output=(
        "Exactly 3 distinct technology news stories, "
        "each with a headline, source URL, publication date "
        "and short factual summary."
    ),
    agent=researcher
)

# 6. Newsletter writing task
write = Task(
    description=(
        "Use the research provided by the Researcher. "
        "Create a simple and engaging technology newsletter "
        "containing all 3 stories and why they matter."
    ),
    expected_output=(
        "Exactly 5 lines in total. "
        "Line 1: Tech in 5 Lines. "
        "Lines 2-4: Three numbered news stories. "
        "Line 5: Why it matters, in one short line. "
        "No additional lines."
    ),
    agent=writer,
    context=[find]
)

# 7. Create Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[find, write],
    process=Process.sequential,
    verbose=True
)

# 8. Execute the Crew
result = crew.kickoff()

# 9. Display final newsletter
print(result)
