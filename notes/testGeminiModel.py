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

input_data = []
possible_instructions = ["ping pong", "dancing", "rearrangement", "set up plates"]

input_prompt = "Play ping pong and then play dance"

scaffolded_prompt = "Give a detailed step by step plan for the following input for a robot in English steps that are easy to understand, with no other numbers. There should be no headings, just a series of tasks to do total. It should just be a list of tasks with numerical order, with no seperation." + input_prompt + ". "
scaffolded_prompt += "Separate it into only the following instructions: "

for instr in possible_instructions:
    scaffolded_prompt += instr + " "

confidence = 0
while(confidence < 85):
    response = model.generate_content(scaffolded_prompt)
    print(response.text)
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
        print("confidence", confidence, " \n");
    except:
        print("fail, this was the output ", string_confidence, "\n")
        confidence = 0

#print(response)


# to_markdown(response.text)
#print(response.text)




