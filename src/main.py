#************************ IMPORTS ************************

import pathlib
import textwrap

import os
from dotenv import load_dotenv

"""
package dependencies you might need:

(make sure python is installed eg. via brew)
pip install google
pip install google-generativeai
pip install python-dotenv
pip install ipython

"""

import google.generativeai as genai

from IPython.display import display
from IPython.display import Markdown



#******************* GEMINI API KEYS ************************

""" keys: do not modify """

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-pro')

#************************ CODE ************************
#start here