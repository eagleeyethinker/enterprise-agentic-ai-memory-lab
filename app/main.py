
from agents.workflow import build_graph

if __name__ == "__main__":
    graph = build_graph()
    while True:
        user_input = input("You: ")
        result = graph.invoke({"input": user_input})
        print("\nAgent:\n", result["output"])
