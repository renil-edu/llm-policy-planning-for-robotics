import pathlib
import textwrap

"""
package dependencies you might need:

(make sure python is installed eg. via brew **MAKE SURE >Python 3.9**)
pip install google
pip install google-generativeai

"""

import google.generativeai as genai

from IPython.display import display
from IPython.display import Markdown

import os
from dotenv import load_dotenv

# def to_markdown(text):
#   text = text.replace('•', '  *')
#   return Markdown(textwrap.indent(text, '> ', predicate=lambda _: True))

""" keys: do not modify """

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
API_KEY = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-pro')

# create script.py
SCRIPT_BOILERPLATE = '''# import boilerplate here
# (we have none right now)

# start of generated script
if __name__ == '__main__':
'''
def create_script(function_list: list[str]) -> None:
    with open('script.py', 'w') as s:
        s.write(SCRIPT_BOILERPLATE)
        for function in function_list:
            s.write(f'\t{function}\n')
    return

#generate the string (this will need to be updated when we make it better)
def create_subtask_string(subtask_string_raw):
    result_subtask_string = "Give a detailed step by step plan for the following input for a robot in English steps that are easy to understand, with no other numbers. There should be no headings, just a series of tasks to do total. It should just be a list of tasks with numerical order, with no seperation." + subtask_string_raw + ". "
    result_subtask_string += "Separate it using whichever of the following instructions is necessary, meaning you do not have to use all of the instructions if they are not necessary: "
    for instr in possible_instructions:
        result_subtask_string += instr + " "
    result_subtask_string += "Implement the instructions using a numbered list starting at 1"
    return result_subtask_string

input_data = []
possible_instructions = ["ping_pong()", "dancing()", "rearrangement()", "set_up_plates()"]

input_prompt = "Play ping pong and then play dance, and then put these books back on the shelf in the correct order"
input_prompt = str(input("What do you want me to do? \n"))

scaffolded_prompt = "Give a detailed, numbered, and step by step plan for the following input for a robot who can only call the following functions, with no other numbers. There should be no headings, just a series of function calls (specified exactly above) preceeded by their ordering. Do not do any extraneous actions, only what is necessary. Do this in as few calls as possible." + input_prompt + ". "
scaffolded_prompt += "Separate it using the minimum of whichever of the following instructions is necessary: "

for instr in possible_instructions:
    scaffolded_prompt += instr + " "

scaffolded_prompt += "Implement the instructions using a numbered list starting at 1"
confidence = 0
final_output = []
queue = []
queue.append(scaffolded_prompt)
max_iterations = 15
curr_iterations = 0
while(len(queue) > 0 and curr_iterations < max_iterations):
    curr_prompt = queue.pop(0)
    response = model.generate_content(curr_prompt)
    while(response.text[0] != '1'): # get the correct format
        response = model.generate_content(curr_prompt)

    #from the response, we now want to process it and generate subprompts.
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
                    instruction_buffer = instr #mark this as our instruction

        if(add_to_hierarchy_between_queue):
            final_subtask_string = create_subtask_string(subtask_string)
            queue.append(final_subtask_string)
        else:
            final_output.append(instruction_buffer)

        #we want to increase the number we are looking for
        count_looking_for += 1 

    confidence_text = model.generate_content("output exactly 1 number with your confidence level in percent for the previous instruction")
    i = 0
    while(i < len(confidence_text.text)):
        if(confidence_text.text[i] == '%'): #go until we get to a percent
            break
        i += 1
    string_confidence = ""
    i -= 1
    while(confidence_text.text[i] != ' ' and i >= 0):
        string_confidence = confidence_text.text[i] + string_confidence
        i -= 1
    try:
        confidence = int(string_confidence) #parse the value to a number
    except:
        confidence = 0
    curr_iterations += 1
    print(curr_iterations)

if(curr_iterations >= max_iterations):
    print("Generation failed, model output this: ")
create_script(final_output)
print(final_output)

