# LangChain's core idea: everything is a Runnable, composed with | (LCEL)
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnableParallel, RunnablePassthrough

docs = {"terminate": "Section 5(b)(vi): termination if NAV falls 25% in a month, unless cured in 3 business days.",
        "margin": "Paragraph 13: initial margin 15% of notional."}
retriever = RunnableLambda(lambda q: [v for k, v in docs.items() if k in q.lower()])  # swap: vector store retriever

prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer only from the context and cite the section. Context:\n{context}"),
    ("human", "{question}")])
llm = FakeListChatModel(responses=["On a 25% monthly NAV fall not cured in 3 business days [Section 5(b)(vi)]."])  # swap: ChatOpenAI, ChatAnthropic...

chain = (RunnableParallel(context=retriever | RunnableLambda("\n".join), question=RunnablePassthrough())
         | prompt | llm | StrOutputParser())

print(chain.invoke("When can the counterparty terminate?"))
print(type(chain).__name__, "->", [type(s).__name__ for s in chain.steps])
# The same chain also supports .batch([...]), .stream(...), and async .ainvoke(...) for free.
