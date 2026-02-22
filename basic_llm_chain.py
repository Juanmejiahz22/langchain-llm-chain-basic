"""
Basic LangChain LLM Chain Implementation

Author: Juan Mejia
Date: February 2026
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


def main():
    print("=" * 60)
    print("Basic LangChain LLM Chain Tutorial")
    print("=" * 60)
    
    print("\n[Step 1] Initializing OpenAI Language Model...")
    model = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    print("[SUCCESS] LLM initialized")
    
    print("\n[Step 2] Creating Prompt Template...")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that provides concise and informative answers."),
        ("human", "{question}")
    ])
    print("[SUCCESS] Prompt template created")
    
    print("\n[Step 3] Setting up Output Parser...")
    parser = StrOutputParser()
    print("[SUCCESS] Output parser ready")
    
    print("\n[Step 4] Building the Chain...")
    chain = prompt | model | parser
    print("[SUCCESS] Chain assembled")
    
    print("\n[Step 5] Testing the Chain...")
    print("-" * 60)
    
    q1 = "What is LangChain?"
    print(f"\nQuestion 1: {q1}")
    answer1 = chain.invoke({"question": q1})
    print(f"Answer: {answer1}")
    
    q2 = "Explain the concept of Retrieval-Augmented Generation in one paragraph."
    print(f"\n\nQuestion 2: {q2}")
    answer2 = chain.invoke({"question": q2})
    print(f"Answer: {answer2}")
    
    q3 = "What are the benefits of using prompt templates in LangChain?"
    print(f"\n\nQuestion 3: {q3}")
    answer3 = chain.invoke({"question": q3})
    print(f"Answer: {answer3}")
    
    print("\n" + "=" * 60)
    print("Tutorial completed successfully!")
    print("=" * 60)


def advanced_example():
    print("\n\n" + "=" * 60)
    print("Advanced Example: Multiple Input Variables")
    print("=" * 60)
    
    model = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert {role}."),
        ("human", "Explain {topic} to a {audience} in {style} style.")
    ])
    
    chain = prompt | model | StrOutputParser()
    
    result = chain.invoke({
        "role": "computer science professor",
        "topic": "vector databases",
        "audience": "beginner",
        "style": "simple and friendly"
    })
    
    print(f"\nResponse:\n{result}")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
    advanced_example()
