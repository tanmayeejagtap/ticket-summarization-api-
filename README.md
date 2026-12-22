
# Ticket Summarization API

## Overview
A REST API developed using FastAPI to summarize
customer support tickets and extract important
information.

## Features
- FastAPI REST endpoint
- Pydantic request and response validation
- Structured LLM prompting
- JSON response parsing
- Fallback handling for invalid LLM output
- Automated testing using Pytest

## API Endpoint

POST /summarize-ticket

### Sample Request

{
  "ticket_id": "TKT101",
  "text": "I cannot log into my account."
}

### Response

{
  "ticket_id": "TKT101",
  "summary": "Customer cannot access their account.",
  "category": "Login Issue",
  "priority": "High",
  "action_items": [
    "Verify customer credentials",
    "Check account status"
  ],
  "source": "llm"
}

## Installation

pip install -r requirements.txt

## Run Application

uvicorn main:app --reload

## Run Tests

pytest -v

## API Documentation

http://127.0.0.1:8000/docs
