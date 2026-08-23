from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.middleware import SummarizationMiddleware
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
os.getenv("OPENAI_API_KEY")


class Chatbot():
    def __init__(self):
        model = ChatOpenAI(model='gpt-4o-mini', temperature=0.7)
        system_prompt =  """You are an AI Chatbot. 
            
            ### TASKS
            * Answer the user questions with you knowledge
            * Never Lie to the user
            * Help them to best of your ability

            ### Important
            * Keep responses short
            * NO filbustering
            """
        summary_node = SummarizationMiddleware(
            model = model,
            max_tokens_before_summary= 5000,
            max_summary_tokens= 5000,
        )

        checkpointer = InMemorySaver()

        self.agent = create_agent(
            model=model,
            tools = [],
            checkpointer=checkpointer,
            system_prompt=system_prompt,
            middleware=[
                summary_node
            ]
        )
        self.config = {
            'configurable': {'thread_id': 'user-01'}
        }

    def talk_to_chatbot(self, message):
        message = {'messages': [{"role": "user", 
                                'content': f'{message}'}]}
        response = self.agent.invoke(
            message,
            config=self.config
        )

        return response['messages'][-1].content

    def stream_chatbot(self, message):
        message = {'messages': [{"role": "user", 
                                'content': f'{message}'}]}

        for chunk, _ in self.agent.stream(message, config=self.config, stream_mode='messages'):
            if chunk.content:
                yield chunk.content        
        
