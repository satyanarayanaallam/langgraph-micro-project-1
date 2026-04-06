from fastapi import FastAPI
from graph.graph_builder import build_graph
from graph.state import MessagesState

app = FastAPI()
graph = build_graph()

@app.post("/run")
async def run_graph(state: MessagesState):
    result = graph.invoke(state, stream=False)
    return result
