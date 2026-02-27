
from langgraph.graph import StateGraph, END
from typing import TypedDict
from langchain_ollama import ChatOllama

from memory.short_term import ShortTermMemory
from memory.durable_memory import DurableMemory
from memory.semantic_memory import SemanticMemory
from memory.retrieval_memory import RetrievalMemory

class AgentState(TypedDict):
    input: str
    output: str

llm = ChatOllama(model="llama3")
short_memory = ShortTermMemory()
durable_memory = DurableMemory()
semantic_memory = SemanticMemory()
retrieval_memory = RetrievalMemory()

def agent_node(state: AgentState):
    query = state["input"]
    short_memory.add(query)
    retrieved = retrieval_memory.search(query)
    semantic = semantic_memory.relationships("Policy")
    context = "\n".join(retrieved)
    prompt = f"Context: {context}\nQuestion: {query}"
    response = llm.invoke(prompt)
    durable_memory.log({
        "input": query,
        "retrieval": retrieved,
        "semantic": semantic,
        "output": response.content
    })
    return {"output": response.content}

def build_graph():
    builder = StateGraph(AgentState)
    builder.add_node("agent", agent_node)
    builder.set_entry_point("agent")
    builder.add_edge("agent", END)
    return builder.compile()
