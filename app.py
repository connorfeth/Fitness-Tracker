from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

stats = input("What is your current weight, height, and age? ")
goals = input("What are your fitness goals? ")


response = client.models.generate_content(
    system_instruction="Based on the user's stats and goals, provide a workout routine, and a diet plan for the week",
    model="gemini-2.5-flash",
    contents=[
        f"User stats: {stats}",
        f"Fitness goals: {goals}"
    ]
)
print(response.text)

