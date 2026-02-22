# Basic LangChain LLM Chain Tutorial

## Table of Contents
- [Overview](#overview)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Code](#running-the-code)
- [Code Explanation](#code-explanation)
- [Examples](#examples)
- [Troubleshooting](#troubleshooting)

## Overview

This project demonstrates the fundamental concepts of LangChain, a framework for developing applications with language models. It creates a basic LLM Chain using OpenAI's GPT models.

## Architecture

The project follows a simple but powerful architecture:

```
User Input
    ↓
Prompt Template (formats the input)
    ↓
Language Model (OpenAI GPT-3.5-turbo)
    ↓
Output Parser (extracts string response)
    ↓
Final Response
```

### Key Components

1. **ChatOpenAI**: The language model interface
   - Connects to OpenAI's API
   - Configurable temperature for creativity control
   - Supports various GPT models

2. **ChatPromptTemplate**: Structures prompts consistently
   - System message: Sets the AI's behavior/role
   - Human message: Contains the user's question
   - Supports multiple variables

3. **StrOutputParser**: Extracts clean text output
   - Converts LLM response to string format
   - Simplifies output handling

4. **Chain (|)**: Pipes components together
   - Uses LangChain Expression Language (LCEL)
   - Enables component composition
   - Flows data from left to right

## Prerequisites

- Python 3.8+
- OpenAI API key ([get one here](https://platform.openai.com/))
- Basic Python knowledge
- Terminal/command line access

## Installation

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd langchain-llm-chain-basic
```

### Step 2: Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

### Step 1: Create Environment File

Copy the example environment file:

```bash
cp .env.example .env
```

**On Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

### Step 2: Add Your OpenAI API Key

Open the `.env` file and add your API key:

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
```

Note: Never commit your `.env` file to Git.

## Running the Code

Run the main script:

```bash
python basic_llm_chain.py
```

The script demonstrates:
1. Initializing the OpenAI model
2. Creating a prompt template
3. Building and executing a chain
4. Processing multiple example queries

## Code Explanation

Initializing the model:

```python
model = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY")
)
```

Creating a prompt template:

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant..."),
    ("human", "{question}")
])
```

Building the chain:

```python
chain = prompt | model | parser
```

The `|` operator creates a pipeline where data flows from left to right.

Invoking the chain:

```python
answer = chain.invoke({"question": "What is LangChain?"})
```

## Examples

Simple query:

```python
chain = prompt | model | parser
answer = chain.invoke({"question": "What is machine learning?"})
```

Multiple variables:

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert {role}."),
    ("human", "Explain {topic} to a {audience}.")
])

chain = prompt | model | StrOutputParser()
answer = chain.invoke({
    "role": "data scientist",
    "topic": "neural networks",
    "audience": "beginners"
})
```

## Troubleshooting

**"No module named 'langchain'"**

Make sure you activated the virtual environment and installed dependencies:
```bash
pip install -r requirements.txt
```

**"Incorrect API key provided"**

Check that your `.env` file exists and the key is correct (starts with `sk-`).

**"Rate limit exceeded"**

You've hit OpenAI's usage limits. Wait a few minutes or upgrade your plan.

**Import errors**

Verify you're using Python 3.8+:
```bash
python --version
```

## Additional Resources

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [LangChain Expression Language](https://python.langchain.com/docs/expression_language/)

## Notes

- The script runs two demonstrations: basic and advanced
- Responses may vary due to the temperature setting
- API calls have associated costs
- Keep your API key secure

---

**Author**: Juan Mejia  
**Date**: February 2026  
**Framework**: LangChain  
**LLM Provider**: OpenAI
