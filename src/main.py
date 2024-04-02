#************************ IMPORTS ************************

import pathlib
import textwrap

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

genai.configure(api_key="AIzaSyCX26sNsvi880T7V_Yrl94yO9TxXbnerbo")
model = genai.GenerativeModel('gemini-pro')

#************************ CODE ************************
#start here