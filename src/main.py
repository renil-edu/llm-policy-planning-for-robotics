import pathlib
import textwrap
import google.generativeai as genai
from IPython.display import display
from IPython.display import Markdown
import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-pro')

# Fetch task
def get_task(task_loc: str) -> str:
    # Grab from task.txt
    with open(task_loc, 'r') as t:
        task = t.read().replace('\n', ' ')

    return task

# Fetch and form prompt template string
def form_prompt(task: str) -> str:
    # Grab from prompt_template.txt
    with open('src/prompt_template.txt', 'r') as p:
        prompt_template = p.read()

    # Form prompt string
    prompt_template += f'\n\n[TASK]: {task}'

    return prompt_template

def prompt_llm(prompt: str) -> list[str]:
    # Get raw output
    output_raw = model.generate_content(prompt).text

    # Split by spaces
    output = output_raw.split(' ')

    return output

# Create script.py
def create_script(function_list: list[str]) -> None:
    # Get from script_template.txt
    with open('src/script_template.txt', 'r') as t:
        script_template = t.read()

    # Fill in template
    with open('script.py', 'w') as s:
        s.write(script_template)
        for function in function_list:
            s.write(f'\t{function}\n')
    return

def main(main_src=None):
    # Get task location
    task_loc = main_src if main_src else 'src/task.txt' if len(sys.argv) == 1 else sys.argv[1]

    # Fetch task
    task = get_task(task_loc)
    print(task)

    # Fill in prompt template
    prompt = form_prompt(task)
    print(prompt)

    # Get result funciton list
    result = prompt_llm(prompt)
    print(result)

    # Fill in script.py
    create_script(result)
 
    # Output for testing
    out_loc = f'out/{os.path.splitext(os.path.basename(task_loc))[0]}.out'
    with open(out_loc, 'w') as o:
        o.write(f'{result}')

if __name__ == '__main__':
    main()
