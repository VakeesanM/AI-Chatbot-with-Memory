# Overview

This is a AI Chatbot with short-term memory. 

## How it works

When speaking with the user, it remembers the last 5000 tokens. However, everything afterwards, will be summarized. This does work well, but comes it its own fair share of flaws.

Possible Flaws with this method of memory:
* Agent may forget certain details over some time.
* Agent may treat certain information as less important, and not include them in the memory summary


## How to Run it Loccally

```bash
git clone "https://github.com/VakeesanM/AI-Chatbot-with-Memory.git"
cd "AI-Chatbot-with-Memory"
mkdir .env
# Get a API key from openAI and past into .env
pip install -r requirements.text
streamlit run "src/main.py" 

```