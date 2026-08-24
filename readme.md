# Overview

This is a AI Chatbot with short-term memory. The purpose of this project was for me to learn more about agent memory. 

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
# Get a API key from openAI and paste into .env
pip install -r requirements.text
streamlit run "src/main.py" 

```


### What I learned

I learned about memory saving, summarization of older parts of the context, and the retention of old messages. I already knew about these concepts; however, that knowledge came from LangChain's old memory system, which has long since become deprecated. So, this project really allowed me to understand the new memory types within LangChain.

### Difficulty I Faced

This project was generally straightforward, though I did face a few problems dealing with the new code structure of LangChain.