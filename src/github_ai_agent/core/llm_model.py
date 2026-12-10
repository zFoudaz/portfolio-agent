from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from github_ai_agent.config import settings

model = ChatOpenAI(
    model = settings.OPENAI_MODEL,
    api_key = settings.OPENAI_API_KEY,
    base_url= settings.OPENAI_BASE_URL
)

if __name__ == '__main__':
    print(model.invoke('hello'))