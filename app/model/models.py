import os
from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

load_dotenv()


def load_mistral_llm():
    model = ChatMistralAI(
        model="mistral-small-latest",
        api_key=os.getenv("MISTRAL_API_KEY"),
        temperature=0
     )
    return model

