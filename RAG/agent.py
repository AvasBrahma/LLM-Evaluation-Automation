import tools as tl
from prompts import system_prompt
from langchain_openai import ChatOpenAI
from tools import collecting_info
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from objects import Answer


llm=ChatOpenAI(model_name="gpt-4", temperature=0.0, max_tokens=500)

agent = create_agent(
    llm=llm, 
    tools=[collecting_info], 
    system_message=system_prompt,
    response_format=Answer
    )

def ask(question)-> dict:
    """
    Function to ask a question to the agent and retrieve the answer.
    """
    tl.last_retrieved_context = []  # Reset the last retrieved context before each 
    result=agent.invoke(
        {
            "messages":[HumanMessage(content=question)]
        }
    )

    structured_response=result["structured_response"]

    return(
        {
            "answer": structured_response.answer,
            "context": structured_response.context,
        }
    )