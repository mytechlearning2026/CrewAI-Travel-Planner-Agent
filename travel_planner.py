from dotenv import load_dotenv
load_dotenv()

from crewai import Agent, Task, Crew

city = input("Which city would you like to explore? ")

travel_agent = Agent(
    role="Travel Planner",
    goal="Find the best tourist attractions in {city}",
    backstory="You are an experienced travel planner who helps people discover amazing places to visit.",
    verbose=True
)

travel_task = Task(
    description="Suggest exactly 3 must-visit places in {city}. For each place, explain why it is worth visiting and provide a short description.",
    expected_output="A list of exactly 3 tourist attractions in the city, with a brief description of each place and why it is worth visiting.",
    agent=travel_agent
)

travel_crew = Crew(
    agents=[travel_agent],
    tasks=[travel_task],
    verbose=True
)

result = travel_crew.kickoff(inputs={"city": city})

print(result)