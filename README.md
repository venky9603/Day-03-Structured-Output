# Structured Output Generator using Gemini API

## Overview

A Python-based application that demonstrates how to generate structured JSON responses from unstructured text using Google's Gemini API.

This project focuses on one of the most important production use cases of Large Language Models—extracting structured information that can be directly consumed by downstream applications instead of generating free-form text.

---

## Features

- Gemini API integration
- Structured JSON generation
- Prompt-based information extraction
- JSON parsing
- Response validation
- Exception handling
- Modular project architecture
- Environment variable management

---

## Architecture

```
                User Input
                     │
                     ▼
          Unstructured Text
                     │
                     ▼
          Prompt Construction
                     │
                     ▼
          Gemini API Request
                     │
                     ▼
        Structured JSON Response
                     │
                     ▼
         JSON Validation & Parsing
                     │
                     ▼
           Display Structured Data
```

---

## Tech Stack

### Programming Language
- Python

### LLM Provider
- Google Gemini API

### Libraries
- google-genai
- python-dotenv

### Concepts
- Prompt Engineering
- Structured Output Generation
- JSON Parsing
- Response Validation
- Exception Handling

---

## Project Structure

```
Day-03-Structured-Output/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── llm.py
│   ├── prompts.py
│   ├── parser.py
│   ├── validator.py
│   ├── config.py
│   └── logger.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
```

### Navigate to the project

```bash
cd Day-03-Structured-Output
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_api_key_here

TEMPERATURE=0.2
MAX_OUTPUT_TOKENS=2048
TOP_P=0.9
TOP_K=40
```

---

## Run the Application

```bash
python -m app.main
```

---

## Example

### Input

```
John Doe is a Data Scientist with 5 years of experience in Python,
Machine Learning and Generative AI. He lives in Hyderabad.
```

### Output

```json
{
  "name": "John Doe",
  "role": "Data Scientist",
  "experience": 5,
  "skills": [
    "Python",
    "Machine Learning",
    "Generative AI"
  ],
  "location": "Hyderabad"
}
```

---

## Key Concepts Implemented

### Structured Output Generation

Generate machine-readable JSON instead of plain text.

### Prompt Engineering

Design prompts that consistently produce structured responses.

### JSON Parsing

Convert LLM responses into Python dictionaries for downstream processing.

### Response Validation

Validate generated JSON before using it within the application.

### Exception Handling

Gracefully handle invalid responses and parsing errors.

### Modular Architecture

Separate application logic into reusable components for maintainability and scalability.

---

## Learning Outcomes

By completing this project, you will understand:

- How to generate structured outputs from LLMs.
- How to design prompts for reliable JSON responses.
- How to parse and validate LLM-generated JSON.
- How structured outputs are integrated into production AI applications.

---

## Future Improvements

- Support multiple extraction schemas
- Dynamic JSON schema generation
- PDF information extraction
- Resume parsing
- Invoice data extraction
- Function calling integration
- FastAPI deployment
- Streamlit interface

---

## Author

**Maragoni Venkatesh**

GenAI & Agentic AI Engineer | Data Science Enthusiast