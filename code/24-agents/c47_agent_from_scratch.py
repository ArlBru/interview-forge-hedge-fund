# Build a tool-calling research agent from scratch with LangChain primitives
# Steps: model -> structured output schema -> prompt template -> tools -> agent loop -> parse
import json, pathlib, tempfile
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool
from pydantic import BaseModel, Field

# 1. Model + API keys: never in code. Locally a git-ignored .env loaded with python-dotenv;
#    in production a secrets manager. The real model is one line, then bind the tools:
#    from langchain_anthropic import ChatAnthropic   (or langchain_openai.ChatOpenAI)
#    llm = ChatAnthropic(model="<model-name>").bind_tools(list(TOOLS.values()))

# 2. Structured output: the shape your code expects back
class ResearchBrief(BaseModel):
    topic: str = Field(description="what was researched")
    summary: str
    sources: list[str]
    tools_used: list[str]
parser = PydanticOutputParser(pydantic_object=ResearchBrief)

# 3. Prompt template: instructions + format instructions + the question + a scratchpad
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a hedge-fund research assistant. Use tools when needed, then answer ONLY "
               "in this format:\n{format_instructions}"),
    ("human", "{query}"),
    MessagesPlaceholder("agent_scratchpad"),          # tool calls and results accumulate here
]).partial(format_instructions=parser.get_format_instructions())

# 4. Tools: the docstring and type hints become the schema the model sees
DOCS_KB = {"terminate": "ISDA Section 5(b)(vi): termination if NAV falls 25% in a month, unless cured in 3 business days."}
@tool
def search_agreements(query: str) -> str:
    """Search Optional Stopping Capital's legal agreements for a question."""   # a 'prebuilt-style' lookup tool
    return next((v for k, v in DOCS_KB.items() if k in query.lower()), "No matching section.")

OUT = pathlib.Path(tempfile.gettempdir()) / "research_output.txt"
@tool
def save_to_file(text: str) -> str:
    """Save the final research brief to a text file."""                  # a custom tool with a side effect
    OUT.write_text(text); return f"saved to {OUT.name}"
TOOLS = {t.name: t for t in (search_agreements, save_to_file)}

# 5. The agent loop: what AgentExecutor / LangGraph's prebuilt agents do for you
def run_agent(llm, query, max_steps=5):
    messages = prompt.invoke({"query": query, "agent_scratchpad": []}).to_messages()
    for _ in range(max_steps):                                   # bounded: no runaway loops
        ai = llm.invoke(messages); messages.append(ai)
        if not ai.tool_calls:                                     # no tool requested: final answer
            return parser.parse(ai.content)                       # 6. parse into the Pydantic model
        for call in ai.tool_calls:                                # execute each requested tool
            result = TOOLS[call["name"]].invoke(call["args"]) if call["name"] in TOOLS else "unknown tool"
            messages.append(ToolMessage(content=result, tool_call_id=call["id"]))
    raise RuntimeError("step budget exhausted")

# A scripted stand-in for the tool-bound model, so this runs without an API key
class ScriptedLLM:
    def __init__(self):
        self.turns = iter([
            AIMessage(content="", tool_calls=[{"name": "search_agreements", "args": {"query": "terminate"}, "id": "c1"}]),
            AIMessage(content="", tool_calls=[{"name": "save_to_file", "args": {"text": "Termination: 25% NAV fall, 3-day cure"}, "id": "c2"}]),
            AIMessage(content=json.dumps({"topic": "swap termination rights", "summary": "Counterparty may terminate on a 25% monthly NAV fall not cured in 3 business days.",
                                          "sources": ["Goldman ISDA, Section 5(b)(vi)"], "tools_used": ["search_agreements", "save_to_file"]}))])
    def invoke(self, messages): return next(self.turns)

print("tool schema the model sees:", search_agreements.args)
brief = run_agent(ScriptedLLM(), "When can Goldman terminate our swaps? Save a short brief.")
print(type(brief).__name__, "->", brief.summary, "|", brief.sources, "|", brief.tools_used)
print("file written:", OUT.read_text())
