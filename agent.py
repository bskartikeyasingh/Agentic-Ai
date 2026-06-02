#create wtih multi agent with llm
#pip install crewai
import os
from crewai import Agent,Task,Crew,LLM,Process
#set GEMINI_API_KEY=
os.environ["GEMINI_API_KEY"]=""
#GEMINI AI AGENT
llm=LLM(
    model="google/gemini-2.5-flash",
    temperature=0.4
)
#user input for the task
#Agent I Event planner 
FoodAgent=Agent(
    role="Food Planner",
    goal="Plan a food recipe for a vegan persons",
    backstory="You are experienced cheff who have great knowledge about vegan food",
    verbose=True,
    llm=llm
)
food_name="Legumes"
guests=200
date="2026-2-2"
budget=5000
Category="Vegan "

foodtask1=Task(
    description=f"""
food name :{food_name}
Guests:{guests}
Date:{date}
Category:{Category}
budget:{budget}
Give:
1.food suggestion
2.recipe recomnedation
3.food  decoration ideas
    """,
    expected_output="A food recipe is created using AI agents",
    agent=FoodAgent
)
#crew pipeline
crew = Crew(
    agents=[FoodAgent],
    tasks=[foodtask1],
    process=Process.sequential,
    verbose=True
)
#RUN THE CREW
results=crew.kickoff()
print("crew compiled.Results:")
print(results)









