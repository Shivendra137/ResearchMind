from langchain.agents import create_agent 

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import StrOutputParser

from tools import web_search, scrape_url

from dotenv import load_dotenv
load_dotenv()

# model setup 

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

#Ist agent 
def build_search_agent(): 
    return create_agent(
        model = llm,
        tools = [web_search]
    )

#Agent = LLM + tools + decision-making loop.

# The execution flow:
# 1. User gives a research topic.
# 2. LLM receives the task.
# 3. LLM decides whether to call web_search.
# 4. Tool executes and returns search results.
# 5. LLM observes the results and produces a response.

#2nd agent 
def build_reader_agent():
    return create_agent(
        model = llm,
        tools = [scrape_url]
    )


# write chain 

writer_prompt = ChatPromptTemplate.from_messages([

     ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional.""")
])

write_chain = writer_prompt | llm | StrOutputParser() #This is a chain using LCEL pipeline.

#Chain = predefined sequence of operations involving LLMs and other components.

#critic_chain 

critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()

# Component	Type	Responsibility
# Search Agent	AI Agent	Searches web using Tavily
# Reader Agent	AI Agent	Scrapes webpages using scrape_url
# Writer	LLM Chain	Generates research report
# Critic	LLM Chain	Evaluates the generated report