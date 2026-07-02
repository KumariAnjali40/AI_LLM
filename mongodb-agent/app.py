from graph import graph
from langchain.messages import HumanMessage


while True:

    query = input("\nYou: ")

    if query.lower() == "exit":
        break

    response = graph.invoke(
        {
            "messages": [
                HumanMessage(content=query)
            ]
        }
    )

    print(
        "\nAssistant:",
        response["messages"][-1].content
    )