from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_core.callbacks import BaseCallbackHandler
from dotenv import load_dotenv
import os


load_dotenv()


db = SQLDatabase.from_uri(os.getenv("DATABASE_URL"))


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=os.getenv('API_KEY'))


agent_executor = create_sql_agent(llm, db=db, agent_type="openai-tools", verbose=True)



class SQLCaptureHandler(BaseCallbackHandler):
    def __init__(self):
        self.last_query = None

    def on_tool_start(self, serialized, input_str, **kwargs):
        if isinstance(input_str, dict) and "query" in input_str:
            self.last_query = input_str["query"]

    def on_chain_start(self, serialized, inputs, **kwargs):
        if isinstance(inputs, dict):
            possible_query = inputs.get("query") or inputs.get("input") or ""
            if isinstance(possible_query, str) and possible_query.strip().lower().startswith("select"):
                self.last_query = possible_query


def ask_database(question: str):

    try:
        handler = SQLCaptureHandler()

        output = agent_executor.invoke(
            {"input": question},
            config={"callbacks": [handler]}
        )

        sql_query = handler.last_query
        result_text = None

        if isinstance(output, dict):
            result_text = output.get("output", "")
        else:
            result_text = str(output)

        return {
            "query": sql_query,
            "result": result_text
        }

    except Exception as e:
        return {
            "query": None,
            "result": f"Error: {e}"
        }
