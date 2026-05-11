from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

#Creating a custum tools with tavily client
# from tavily import TavilyClient
# tavily = TavilyClient()


# @tool
# def search_web(query: str) -> str:
#     """ Tool that searches over internet
#     Args:
#         query: The query to search for
#     Returns:
#         The search results
#     """
#     print(f"Searching for: {query}")
#     return tavily.search(query=query)


#--------------------------------- Using the tavily building search tool from langchain_tavily---------------------------------
tools = [TavilySearch()]
llm = ChatOpenAI(model="gpt-5")
agent = create_agent(model=llm, tools=tools)



def main():
    print("Hello from search-ai-agent!")
    reponse = agent.invoke({"messages":HumanMessage(content="Search for active jobs position for AI engineer in US on linkedin ,take sources from best jobs platforms  ?")})
    print(reponse)

if __name__ == "__main__":
    main()


