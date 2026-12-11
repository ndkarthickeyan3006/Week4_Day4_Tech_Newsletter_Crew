# Week 4 Day 4 – Tech Newsletter Crew

## Project Description
This project demonstrates a two-agent AI crew built using **CrewAI** to research the latest technology news and create a short daily newsletter.

The crew uses two AI agents working together in a sequential process.

## Agents

### 1. Technology News Researcher
- Searches the internet using SerperDevTool.
- Finds the top 3 technology news stories.
- Collects headlines, source URLs, publication dates, and summaries.

### 2. Technology Newsletter Writer
- Receives the researcher's findings.
- Creates a simple and engaging technology newsletter.
- Summarizes the three news stories in exactly five lines.

## Technologies Used
- Python 3.12
- CrewAI
- SerperDevTool
- OpenAI API
- Serper API

## Project Structure
```text
Week4_Day4_Tech_Newsletter_Crew/
│
├── news_crew.py
└── README.md
```

## Installation

Install the required packages:

```bash
pip install "crewai[tools]"
```

## API Key Setup

Set your API keys as environment variables.

**Windows PowerShell:**

```powershell
$env:OPENAI_API_KEY="your_openai_api_key"
$env:SERPER_API_KEY="your_serper_api_key"
```

## Run the Project

Execute the following command:

```bash
python news_crew.py
```

## Expected Output
- Researcher searches for the top 3 technology news stories.
- Research findings are passed to the Writer.
- Writer generates a technology newsletter in exactly five lines.

## Learning Outcome
- Understanding CrewAI agents and tasks.
- Using tools with AI agents.
- Passing task output through context.
- Implementing sequential agent workflows.

---

**Assignment:** Week 4 – Day 4  
**Project:** Build a Two-Agent Crew for a Tech Newsletter
