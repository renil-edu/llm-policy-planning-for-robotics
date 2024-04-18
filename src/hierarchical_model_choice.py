import pathlib
import textwrap
import sys
import google.generativeai as genai
from IPython.display import display
from IPython.display import Markdown
import os
from dotenv import load_dotenv

import anthropic

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
'''GOOGLE API'''
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-pro')

'''ANTHROPIC API'''
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

claude = anthropic.Client(api_key=ANTHROPIC_API_KEY)

def get_claude_response(prompt: str) -> str:
    response = claude.messages.create(
        model="claude-2.1",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": prompt} # <-- user prompt
        ]
    )

    return response.content[0]

def get_gemini_response(prompt: str) -> str:
    response = model.generate_content(prompt)

    return response

# Fetch task
def get_task(loc: str) -> str:
    # Grab from task.txt
    with open(loc, 'r') as t:
        task = t.read().replace('\n', ' ')

    return task

def form_prompt(task: str) -> str:
    # Grab from prompt_template.txt
    with open('src/hierarchical_prompt.txt', 'r') as p:
        prompt_template = p.read()

    # Form prompt string
    prompt_template += f'\n\n[TASK]: {task}'

    return prompt_template

# Dissolve the task into multiple subtasks
possible_instructions = ["ping_pong()", "dancing()", "rearrangement()", "set_up_plates()", "print(\'ERR\')"]
def get_tasks(prompt: str) -> list[str]:
    final_output = []
    queue = []
    queue.append(prompt)

    max_iterations = 15
    curr_iterations = 0
    while(len(queue) > 0 and curr_iterations < max_iterations):
        curr_prompt = queue.pop(0)
        # response = get_gemini_response(curr_prompt)
        response = get_claude_response(curr_prompt)

        while(response.text[0] != '1'): # Get the correct format
            # response = get_gemini_response(curr_prompt)
            response = get_claude_response(curr_prompt)

        # From the response, we now want to process it and generate subprompts.
        count_looking_for = 2
        counter = 0
        while(counter < len(response.text)):
            subtask_string = ""
            while(counter < len(response.text) and (ord(response.text[counter])-48 != count_looking_for)):
                subtask_string += response.text[counter]
                counter += 1
            counter += 1
            add_to_hierarchy_between_queue = True
            instruction_buffer = ""

            prompt_split_by_spaces = subtask_string.split(" ")

            for sub_string in prompt_split_by_spaces:
                for instr in possible_instructions:
                    if(instr.lower() == sub_string.lower() or (instr.lower() in sub_string.lower())):
                        add_to_hierarchy_between_queue = False
                        instruction_buffer = instr # Mark this as our instruction

            if(add_to_hierarchy_between_queue):
                final_subtask_string = form_prompt(subtask_string)
                queue.append(final_subtask_string)
            else:
                final_output.append(instruction_buffer)

            # We want to increase the number we are looking for
            count_looking_for += 1
        curr_iterations += 1

        if(curr_iterations >= max_iterations):
            print("Generation failed, model output this: ")

    return final_output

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
    task_loc = main_src if main_src else 'src/task.txt' if len(sys.argv) == 1 else sys.argv[1]
    input_task = get_task(task_loc)

    scaffolded_prompt = form_prompt(input_task)

    # Separate the prompt into tasks
    final_output = get_tasks(scaffolded_prompt)
    create_script(final_output)
    print(final_output)

    # Output for testing
    out_loc = f'out/{os.path.splitext(os.path.basename(task_loc))[0]}.out'
    with open(out_loc, 'w') as o:
        o.write(f'{final_output}')

if __name__ == '__main__':
    main()
