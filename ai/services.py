from groq import Groq
import os

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_plan(data):

    prompt = f"""
    Create a {data['study_hours']} hour per day study plan.

    Subjects:
    {", ".join(data['subjects'])}

    Exam Date:
    {data['exam_date']}

    Return a day-by-day study schedule.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ]
    )

    return {
        "study_plan": response.choices[0].message.content
    }