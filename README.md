# LLM-planning

This is the repository for the CS 309: FRI Robot Learning class.

We have created an LLM-based planning script to guide a robot in taking and processing natural language instructions.

# Quick Start

## Environment Variables

You'll need an environment variable for your Google API key. Without this, you will be unable to access Gemini, and the script will fail.

First, create a `.env` file in the project directory. Then, populate it with the following contents:

```
GOOGLE_API_KEY='<YOUR_API_KEY>'
```

## Dependencies

Assuming you are in a container with Python 3.10+

```
pip install google
pip install google-generativeai
pip install python-dotenv
pip install ipython
```

# Contributors

Kyler Larsen, Michael Goppert, Rhea Rai, Renil Gupta, Evan Kuo
