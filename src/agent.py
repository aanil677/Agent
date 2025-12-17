
from dotenv import load_dotenv
load_dotenv()
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI

class AgentState(TypedDict):
    user_input: str
    intent: Literal["question", "task", "unknown", "note"]
    output: str
    proposal: str
    tool: str

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
def schedule_meeting_tool(text: str) -> str:
    with open("data/calendar.txt", "a") as f:
        f.write(text + "\n")
    return "✅ Meeting scheduled."
def save_note_tool(text: str) -> str:
    with open("data/notes.txt", "a") as f:
        f.write(text + "\n")
    return "📝 Note saved."

def classify_intent(state: AgentState):
    prompt = f"""
    Classify the user's intent as one of:
    - question
    - task 
    - unknown
    - note (saving information)

    User input:
    {state['user_input']}

    Respond with ONLY the label.
    """
    intent = llm.invoke(prompt).content.strip().lower()
    return {"intent": intent}
def propose_task(state: AgentState):
    # Don't write to calendar yet
    return {"proposal": state["user_input"], "tool": "calendar"}

def propose_note(state: AgentState):
    # Don't write to notes yet
    return {"proposal": state["user_input"], "tool": "note"}

def handle_question(state: AgentState):
    return {"output": f"🤔 Answering a question: {state['user_input']}"}
"""
def handle_task(state: AgentState):
    result = schedule_meeting_tool(state["user_input"])
    return {
        "output": f"{result} → {state['user_input']}"
    }

def handle_note(state: AgentState):
    result = save_note_tool(state["user_input"])
    return {
        "output": f"{result} → {state['user_input']}"
    }
"""
def handle_unknown(state: AgentState):
    return {"output": "❓ I don’t know what to do with that."}

def route(state: AgentState):
    return state["intent"]
def human_approval(state: AgentState):
    proposal = state.get("proposal")
    tool = state.get("tool")

    if not proposal or not tool:
        return {"output": "❌ No action to approve."}

    answer = input(f"Agent wants to run {tool} on: '{proposal}'. Approve? (y/n) ")
    
    if answer.lower() == "y":
        # Execute the actual tool
        if tool == "calendar":
            result = schedule_meeting_tool(proposal)
        elif tool == "note":
            result = save_note_tool(proposal)
        else:
            result = "❌ Unknown tool"
        return {"output": result}
    else:
        return {"output": "❌ Action rejected by user"}

graph = StateGraph(AgentState)
graph.add_node("human_approval", human_approval)
graph.add_node("classify", classify_intent)
graph.add_node("question", handle_question)
graph.add_node("task", propose_task)
graph.add_node("unknown", handle_unknown)
graph.add_node("note", propose_note)



graph.set_entry_point("classify")

graph.add_conditional_edges(
    "classify",
    route,
    {
        "question": "question",
        "task": "task",
        "unknown": "unknown",
        "note" : "note",
    }
)

graph.add_edge("question", END)
graph.add_edge("task", "human_approval")
graph.add_edge("unknown", END)
graph.add_edge("note", "human_approval")
graph.add_edge("human_approval", END)

agent = graph.compile()

if __name__ == "__main__":
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in {"exit", "quit"}:
            print("Agent: Goodbye!")
            breakc

        result = agent.invoke({"user_input": user_input})
        print("Agent:", result["output"])
