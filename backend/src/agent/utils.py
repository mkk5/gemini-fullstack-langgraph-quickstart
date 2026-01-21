import os
from typing import List
from langchain_core.messages import AnyMessage, AIMessage, HumanMessage
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_community.retrievers import BM25Retriever
from langchain_text_splitters import RecursiveCharacterTextSplitter


def get_local_retriever(path: str):
    """Loads text files, splits them, and returns a BM25 retriever."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")

    loader = DirectoryLoader(path, glob="**/*.md", loader_cls=TextLoader)
    docs = loader.load()
    if not docs:
        raise FileNotFoundError(f"Docs not found in {path}")

    # Split documents into smaller chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,  # ~500 tokens per chunk
        chunk_overlap=200,
    )
    splits = text_splitter.split_documents(docs)

    retriever = BM25Retriever.from_documents(splits)
    retriever.k = 2  # Retrieve top 2 relevant chunks
    return retriever


def get_research_topic(messages: List[AnyMessage]) -> str:
    """
    Get the research topic from the messages.
    """
    # check if request has a history and combine the messages into a single string
    if len(messages) == 1:
        research_topic = messages[-1].content
    else:
        research_topic = ""
        for message in messages:
            if isinstance(message, HumanMessage):
                research_topic += f"User: {message.content}\n"
            elif isinstance(message, AIMessage):
                research_topic += f"Assistant: {message.content}\n"
    return research_topic
