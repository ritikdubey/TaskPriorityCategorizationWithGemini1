import os
from dotenv import load_dotenv
# from openai import OpenAI
from google import genai

#  Load env
load_dotenv()

# client =  OpenAI()
client = genai.Client()


# read task from file
def read_tasks(filepath):
    with open(filepath, "r") as f:
        return f.read()

# make a call to open AI with prompt to categorize our tasks

def summarize_text(tasks):
    prompt = f"""
    You are a smart task planning agent.
    Given a list of tasks, categorize them into 3 priority buckets:
    - High Priority
    - Medium Priority
    - Low Priority

    Tasks:
    {tasks}

    Return the response in this format:
    High Priority:
    - task 1
    - task 2

    Medium Priority:
    - task 1
    - task 2

    Low Priority:
    - task 1
    - task 2

"""
    # response = client.chat.completions.create(
    #     model="gpt-4o",
    #     messages=[
    #         {"role":"user", "content":prompt}
    #     ]
    # )

    
    # return response.choices[0].message

    response = client.models.generate_content(
        # model = "gemini-2.5-flash",
        model = "gemini-2.0-flash-lite",
        contents = prompt
    )
    
    print("Response:", response)

    #return response.text
    return response.candidates[0].content.parts[0].text


if __name__ == "__main__":
    task_text = read_tasks("tasks.txt")
    summary = summarize_text(task_text)
    print("\n Task Summary \n")
    print("-"*30)
    print(summary)
