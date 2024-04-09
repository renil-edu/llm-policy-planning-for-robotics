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

#generate the string (this will need to be updated when we make it better)
def create_subtask_string(subtask_string_raw):
    result_subtask_string = "Give a detailed step by step plan for the following input for a robot in English steps that are easy to understand, with no other numbers. There should be no headings, just a series of tasks to do total. It should just be a list of tasks with numerical order, with no seperation." + subtask_string_raw + ". "
    result_subtask_string += "Separate it using whichever of the following instructions is necessary: "
    for instr in possible_instructions:
        result_subtask_string += instr + " "
    result_subtask_string += "Implement the instructions using a numbered list starting at 1"
    return result_subtask_string

input_data = []
possible_instructions = ["ping_pong()", "dancing()", "rearrangement()", "set_up_plates()"]

input_prompt = "Play ping pong and then play dance"

scaffolded_prompt = "Give a detailed step by step plan for the following input for a robot in steps that are easy to understand, with no other numbers. There should be no headings, just a series of tasks to do total. It should just be a list of tasks with numerical order, with no seperation." + input_prompt + ". "
scaffolded_prompt += "Separate it using whichever of the following instructions is necessary: "

for instr in possible_instructions:
    scaffolded_prompt += instr + " "

scaffolded_prompt += "Implement the instructions using a numbered list starting at 1"
confidence = 0
final_output = []
queue = []
queue.append(scaffolded_prompt)
while(len(queue) > 0):
    curr_prompt = queue.pop(0)
    response = model.generate_content(curr_prompt)
    while(response.text[0] != '1'): # get the correct format
        response = model.generate_content(curr_prompt)
    #print(response.text)
    #from the response, we now want to process it and generate subprompts.
    count_looking_for = 2
    counter = 0
    while(counter < len(response.text)):
        subtask_string = ""
        while(counter < len(response.text) and (ord(response.text[counter])-48 != count_looking_for)):
            subtask_string += response.text[counter]
            #print("THIS IS THE THING", ord(subtask_string[counter])-48, " ", response.text[counter], " \n")
            counter += 1
        counter += 1
        #print("THIS IS THE SUBTASK STRING ", subtask_string, "\n")
        add_to_hierarchy_between_queue = True
        instruction_buffer = ""

        prompt_split_by_spaces = subtask_string.split(" ")

        #TODO: Add a counter in this loop to tell us the amount of instructions found so we don't add junk to the list

        for sub_string in prompt_split_by_spaces:
            for instr in possible_instructions:
                if(instr.lower() == sub_string.lower() or (instr.lower() in sub_string.lower())):
                    add_to_hierarchy_between_queue = False
                    instruction_buffer = instr #mark this as our instruction

        #print(add_to_hierarchy_between_queue, " ", prompt_split_by_spaces)
        if(add_to_hierarchy_between_queue):
            final_subtask_string = create_subtask_string(subtask_string)
            queue.append(final_subtask_string)
        else:
            final_output.append(instruction_buffer)

        #we want to increase the number we are looking for
        count_looking_for += 1 

    #print(response.text)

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
        #print("confidence", confidence, " \n")
    except:
        #print("fail, this was the output ", string_confidence, "\n")
        confidence = 0


print(final_output)


# to_markdown(response.text)
#print(response.text)




