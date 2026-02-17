# LLM-planning

This is the repository for our Robot Learning research.

We have created an LLM-based planning script to guide a robot in taking and processing natural language instructions.

**Research paper draft viewable in `LLM Policy Planner Paper.pdf`. This details our abstract, research motivation, methodology, and findings.** 

# Quick Start

## Environment Variables

You'll need an environment variable for your Google API key. Without this, you will be unable to access Gemini, and the script will fail.

First, create a `.env` file in the project directory. Then, populate it with the following contents:

```
GOOGLE_API_KEY='<YOUR_API_KEY>'
```

## Dependencies

Assuming you are in a container with Python 3.9+

### Gemini:

```
pip install google
pip install google-generativeai
pip install python-dotenv
pip install ipython
```

### Minibehavior:

First, clone the repo:
```
https://github.com/StanfordVL/mini_behavior.git
```

Then,
```
pip install gym-minigrid==1.0.3
pip install setuptools==65.5.0
pip install gym==0.21.0
pip install stable-baselines3==1.6.2
```

Potentially may need to upload the wheel version with the following command:
```
pip install --upgrade pip wheel==0.38.4 setuptools==65.5.1 
```

Finally,
```
cd mini_behavior
pip install -e .
```

# Contributors

Kyler Larsen, Michael Goppert, Rhea Rai, Renil Gupta, Evan Kuo
