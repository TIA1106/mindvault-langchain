from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    runs:int
    balls: int
    fours: int 
    sixes:int 
    strike_rate:float 
    boundary_runs: int
    balls_per_boundary: float
    
def calculate_strike_rate(state: State):
    return {
    "strike_rate": (state["runs"] / state["balls"]) * 100
}
    
def calculate_boundary_runs(state: State):
    return {"boundary_runs":(4*state["fours"]+6*state["sixes"])}

def calculate_balls_per_boundary(state: State):
    return {"balls_per_boundary":(state["balls"]/(state["fours"]+state["sixes"]))}

builder=StateGraph(State)
builder.add_node("calculate_strike_rate",calculate_strike_rate)
builder.add_node("calculate_boundary_runs",calculate_boundary_runs)
builder.add_node("calculate_balls_per_boundary",calculate_balls_per_boundary)

builder.add_edge(START,"calculate_strike_rate")
builder.add_edge(START,"calculate_boundary_runs")
builder.add_edge(START,"calculate_balls_per_boundary")

builder.add_edge("calculate_strike_rate",END)
builder.add_edge("calculate_boundary_runs",END)
builder.add_edge("calculate_balls_per_boundary",END)

graph=builder.compile()

result = graph.invoke({
    "runs": 72,
    "balls": 48,
    "fours": 6,
    "sixes": 3
})

print(result)




    
