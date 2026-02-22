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

This project demonstrates the fundamental concepts of **LangChain**, a framework for developing applications powered by language models. This tutorial focuses on creating a basic **LLM Chain** using OpenAI's GPT models.

### What You'll Learn
- How to set up and configure LangChain with OpenAI
- Creating prompt templates for structured interactions
- Building chains by combining components
- Processing LLM outputs efficiently
- Working with multiple input variables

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

Before starting, ensure you have:

- Python 3.8 or higher installed
- An OpenAI API key (get one at [OpenAI Platform](https://platform.openai.com/))
- Basic understanding of Python programming
- Command line/terminal access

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

This will install:
- `langchain` - Core LangChain framework
- `langchain-openai` - OpenAI integration
- `python-dotenv` - Environment variable management
- `openai` - OpenAI Python client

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

**Important**: Never commit your `.env` file to Git! It's already in `.gitignore`.

### Where to Get Your API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign in or create an account
3. Navigate to API keys section
4. Create a new secret key
5. Copy and paste it into your `.env` file

## Running the Code

Once everything is set up, run the main script:

```bash
python basic_llm_chain.py
```

The script will:
1. Initialize the OpenAI language model
2. Create a prompt template
3. Build a processing chain
4. Execute three example questions
5. Run an advanced multi-variable example

### Expected Output

You should see output similar to:

```
============================================================
Basic LangChain LLM Chain Tutorial
============================================================

[Step 1] Initializing OpenAI Language Model...
[SUCCESS] LLM initialized

[Step 2] Creating Prompt Template...
[SUCCESS] Prompt template created

[Step 3] Setting up Output Parser...
[SUCCESS] Output parser ready

[Step 4] Building the Chain...
[SUCCESS] Chain assembled: prompt -> llm -> output_parser

[Step 5] Testing the Chain...
------------------------------------------------------------

Question 1: What is LangChain?
Answer: LangChain is a framework designed to simplify the creation...

...
```

## Code Explanation

### Initialization

```python
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY")
)
```

- **model**: Specifies which GPT model to use
- **temperature**: Controls randomness (0.0 = deterministic, 1.0 = creative)
- **api_key**: Your OpenAI authentication key

### Prompt Template

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant..."),
    ("human", "{question}")
])
```

- **system message**: Defines the AI's role and behavior
- **human message**: Contains user input (uses variables in `{braces}`)

### Building the Chain

```python
chain = prompt | llm | output_parser
```

The `|` operator creates a pipeline:
1. Input goes to `prompt` (formatted)
2. Result goes to `llm` (processed by AI)
3. Output goes to `output_parser` (converted to string)

### Invoking the Chain

```python
response = chain.invoke({"question": "What is LangChain?"})
```

Pass a dictionary with all variables used in your prompt template.

## Examples

### Example 1: Simple Question-Answer

```python
chain = prompt | llm | output_parser
response = chain.invoke({"question": "What is machine learning?"})
print(response)
```

### Example 2: Multiple Variables

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert {role}."),
    ("human", "Explain {topic} to a {audience}.")
])

chain = prompt | llm | StrOutputParser()

response = chain.invoke({
    "role": "data scientist",
    "topic": "neural networks",
    "audience": "high school students"
})
```

### Example 3: Adjusting Temperature

```python
# More deterministic (temperature=0)
llm_precise = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# More creative (temperature=1)
llm_creative = ChatOpenAI(model="gpt-3.5-turbo", temperature=1)
```

## Troubleshooting

### Issue: "No module named 'langchain'"

**Solution**: Make sure you've activated your virtual environment and installed dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "Incorrect API key provided"

**Solution**: 
1. Check that your `.env` file exists
2. Verify your API key is correct (starts with `sk-`)
3. Ensure there are no extra spaces around the key

### Issue: "Rate limit exceeded"

**Solution**: 
- You've hit OpenAI's usage limits
- Wait a few minutes, or
- Upgrade your OpenAI plan

### Issue: Import errors

**Solution**: Make sure you're using Python 3.8+:
```bash
python --version
```

## Additional Resources

- [LangChain Documentation](https://python.langchain.com/)
- [LangChain Quickstart Guide](https://docs.langchain.com/oss/python/langchain/quickstart)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [LangChain Expression Language (LCEL)](https://python.langchain.com/docs/expression_language/)

## Notes

- The script runs two demonstrations: basic and advanced
- Responses may vary due to the temperature setting
- API calls cost money (minimal for testing, but be aware)
- Keep your API key secure and never share it publicly

## Contributing

Feel free to fork this repository and experiment with:
- Different prompt templates
- Various temperature settings
- Alternative OpenAI models (GPT-4, etc.)
- Additional chain components

## License

This project is for educational purposes as part of a university lab assignment.

---

**Author**: Juan Mejia  
**Date**: February 2026  
**Framework**: LangChain  
**LLM Provider**: OpenAI
