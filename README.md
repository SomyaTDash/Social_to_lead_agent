# Social-to-Lead Agentic Workflow

## Project Title
AutoStream Conversational AI Agent

## Company Context
ServiceHive is building Inflx, a platform that converts social media conversations into qualified business leads.

This assignment implements a conversational AI agent for a fictional SaaS company named AutoStream, which provides automated video editing tools for content creators.

---

## Project Overview

The AutoStream AI Agent can:

1. Identify user intent
   - Greeting
   - Product / pricing inquiry
   - High-intent lead
   - General query

2. Retrieve relevant business information from a local knowledge base

3. Answer user questions using retrieval-augmented generation (RAG)

4. Detect purchase intent and begin lead qualification

5. Collect lead details:
   - Name
   - Email
   - Creator Platform

6. Trigger a mock lead capture tool after collecting all required details

---

## Tech Stack

- Python 3.10+
- VS Code
- Hugging Face Inference API
- Scikit-learn
- Requests
- python-dotenv
- JSON Knowledge Base

---

## Project Structure

```text
social-lead-agent/
│── app.py
│── utils.py
│── knowledge.json
│── requirements.txt
│── README.md
│── .env