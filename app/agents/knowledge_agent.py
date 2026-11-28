from app.rag.retriever import retrieve_relevant_documents
from app.utils.llm import llm
from app.prompts.knowledge_prompt import KNOWLEDGE_PROMPT


def build_context(documents: list) -> str:
    sections = []
    for doc in documents:
        source = doc.metadata.get("source", "Unknown")
        doc_id = doc.metadata.get("doc_id", "Unknown")
        sections.append(f"Policy ID: {doc_id}\nSource: {source}\n{doc.page_content}")
    return "\n\n---\n\n".join(sections)


def knowledge_agent(state: dict) -> dict:
    ticket = state["ticket"]
    documents = retrieve_relevant_documents(ticket)
    context = build_context(documents)
    prompt = KNOWLEDGE_PROMPT.format(ticket=ticket, context=context)
    response = llm.invoke(prompt)
    text = response.content if isinstance(response.content, str) else str(response.content)
    return {
        "retrieved_documents": [
            {
                "content": doc.page_content,
                "source": doc.metadata.get("source", "Unknown"),
                "doc_id": doc.metadata.get("doc_id"),
                "chunk_id": doc.metadata.get("chunk_id"),
            }
            for doc in documents
        ],
        "knowledge": text.strip(),
    }



# from app.rag.retriever import retrieve_relevant_documents
# from app.utils.llm import llm
# from app.prompts.knowledge_prompt import KNOWLEDGE_PROMPT


# def build_context(documents: list) -> str:
#     """
#     Formats raw Document objects into a clean string context.
#     """
#     context = ""
#     for doc in documents:
#         source = doc.metadata.get("source", "Unknown")
#         context += f"Source: {source}\n{doc.page_content}\n\n---\n\n"
#     return context.strip()


# def knowledge_agent(state: dict) -> dict:
#     """
#     Knowledge Agent Node:
#     Extracts ticket, retrieves documents, builds context, synthesizes concise 
#     internal knowledge using LLM, and returns state update.
#     """
#     ticket = state["ticket"]

#     # 1. Retrieve raw document chunks
#     documents = retrieve_relevant_documents(ticket)

#     # 2. Convert chunks into a string context
#     context = build_context(documents)

#     # 3. Format prompt and call LLM
#     prompt = KNOWLEDGE_PROMPT.format(
#         ticket=ticket,
#         context=context
#     )

#     response = llm.invoke(prompt)

#     content_str = response.text

#     return {
#          "retrieved_documents": [
#             {
#                 "content": doc.page_content,
#                 "source": doc.metadata.get("source", "Unknown")
#             }
#             for doc in documents
#         ],
#         "knowledge": content_str.strip()
#     }

#     # # Safely extract string content whether content is a str or a list of blocks
#     # content_str = response.content if isinstance(response.content, str) else str(response.content)

#     # return {
#     #     "knowledge": content_str.strip()
#     # }


# # Standalone Independent Test
# if __name__ == "__main__":
#     test_state = {
#         "ticket": "I was charged twice for the same purchase."
#     }

#     print("\n🚀 Testing Knowledge Agent with LLM Synthesis...")
#     result = knowledge_agent(test_state)

#     print("\n=== KNOWLEDGE RESULT ===")
#     print(result["knowledge"])


