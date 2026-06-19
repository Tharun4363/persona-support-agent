# Persona-Adaptive Customer Support Agent

## Overview

This project is an AI-powered customer support assistant that adapts responses based on customer personas. It combines Persona Detection, Retrieval-Augmented Generation (RAG), Knowledge Base Search, and Human Escalation workflows.

The system classifies incoming customer queries into one of three personas:

* Technical Expert
* Frustrated User
* Business Executive

Based on the detected persona, the system retrieves relevant information from a knowledge base and generates an adaptive response. Sensitive issues such as refunds, billing disputes, and legal concerns are automatically escalated with a structured human handoff summary.

---

## Features

### Persona Detection

Detects customer personas using Gemini AI:

* Technical Expert
* Frustrated User
* Business Executive

### Retrieval-Augmented Generation (RAG)

* Document chunking
* Embedding generation
* ChromaDB vector storage
* Semantic search and retrieval

### Adaptive Response Generation

Responses are customized based on the detected persona:

* Technical explanations for experts
* Empathetic guidance for frustrated users
* Concise business-focused responses for executives

### Escalation Logic

Automatically escalates:

* Refund requests
* Billing issues
* Legal concerns
* Missing knowledge base matches

### Human Handoff Summary

Generates structured JSON summaries for support agents.

### Confidence Scoring

Displays persona classification confidence scores.

---

## Technology Stack

* Python
* Streamlit
* Google Gemini API
* ChromaDB
* LangChain Text Splitters
* Python Dotenv

---

## Project Structure

persona-support-agent/

* data/
* src/

  * classifier.py
  * rag_pipeline.py
  * generator.py
  * escalator.py
  * config.py
* app.py
* requirements.txt
* README.md

---

## Setup Instructions

1. Clone the repository

2. Create virtual environment

```bash
python -m venv venv
```

3. Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

5. Create .env file

```env
GEMINI_API_KEY=YOUR_API_KEY
```

6. Run application

```bash
streamlit run app.py
```

---

## Example Queries

Technical Expert:

What are the bearer token authentication requirements?

Frustrated User:

I've tried everything and your website still doesn't work!

Business Executive:

How will this outage impact operations and when will it be resolved?

Escalation:

I want an immediate refund for duplicate charges.

---

## Future Improvements

* Conversation memory
* Multi-language support
* Advanced confidence scoring
* Dashboard analytics
* Additional customer personas

---

## Author

Tharun Kumar
