import pathlib
import textwrap

import google.generativeai as genai

from IPython.display import display
from IPython.display import Markdown


# def to_markdown(text):
#   text = text.replace('•', '  *')
#   return Markdown(textwrap.indent(text, '> ', predicate=lambda _: True))


genai.configure(api_key="AIzaSyCX26sNsvi880T7V_Yrl94yO9TxXbnerbo")
model = genai.GenerativeModel('gemini-pro')

response = model.generate_content("What is the meaning of life?")
# to_markdown(response.text)
print(response.text)
