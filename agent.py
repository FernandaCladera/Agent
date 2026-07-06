from crewai import Crew, Task, Agent, LLM
from crewai_tools import SerperDevTool
from dotenv import load_dotenv
import os

load_dotenv() 


# Create the first LLM
llm = LLM(
    model="openai/gpt-4.1-mini",
    temperature=0.7,
    max_tokens=500
)


# Create the function calling llm
funcction_calling_llm = LLM(
    model="openai/gpt-5-mini",
    temperature=1.1,
    max_tokens=200
)

# Tools
search = SerperDevTool()


# Create the First agent
research = Agent(
    llm=llm,
    fuction_calling_llm=funcction_calling_llm,
    role="Senior AI Research",
    goal="Find promising research in the fiel of quatum computing",
    backstory="You are a veteran quatum computing research with a background in physics.",
    allow_delegation=False,
    tools=[search],
    verbose=1,
)

# Create a task
task1 = Task(
    description ="Search the internet and find 5 examples of promising AI research.",
    expected_output="A detailed bullet point summary on each of the topics. Each bullet point should cover the topic, background and why the innovation is useful.",
    output_file="task1output.txt",
    agent=research
)

# Create the Second agent
writer = Agent(
    llm=llm,
    role="Senior Speech writer",
    goal="Write engaging and witty keynote speeches from provided research",
    backstory="You are a deeply experienced speech writer who has written many keynote speeches.",
    allow_delegation=False,
    verbose=1,
)

# Create a task
task1 = Task(
    description ="Search the internet and find 5 examples of promising AI research.",
    expected_output="A detailed bullet point summary on each of the topics. Each bullet point should cover the topic, background and why the innovation is useful.",
    output_file="task1output.txt",
    agent=research
)


task2 = Task(
    description ="Write an engaging keynote speech on quantum computing",
    expected_output="A detailed keynote speech with an intro, body and conclusion",
    output_file="task2output.txt",
    agent=writer
)


# Put all together with the crew
crew= Crew(agents=[research,writer],tasks=[task1,task2], verbose=1)
print(crew.kickoff())