# Personal Research Agent

A simple agentic AI project that answers research-style questions using Gemini and Google Search grounding. The goal of this project is to demonstrate the core pattern of connecting an LLM to a tool, grounding the response in live web results, and returning a concise answer with citations.

## Overview

This project is intentionally scoped to the basic local workflow:

- take a user question in natural language
- use the built-in Google Search tool to gather relevant sources
- send that context to Gemini 2.5 Flash
- return a short response with source-style citations

It is designed as a clean starting point for learning how agent-based systems work in practice.

## Project Structure

- [research_agent/agent.py](research_agent/agent.py) — defines the agent, model, instructions, and tools
- [research_agent/__init__.py](research_agent/__init__.py) — exposes the agent so ADK can discover it
- [test_agent_smoke.py](test_agent_smoke.py) — a basic smoke test for the agent
- [.env.example](.env.example) — example environment variables

## Prerequisites

Before running the project, make sure you have:

- Python 3.11 or newer
- uv installed
- a Google AI Studio API key

## Setup

1. Copy the example environment file:

   ```bash
   copy .env.example .env
   ```

2. Open [.env](.env) and replace the placeholder value with your real Google AI Studio API key.

3. Install dependencies:

   ```bash
   uv sync
   ```

## Running the Project

### Option 1: Launch the local web UI

```bash
uv run adk web
```

Then open the local URL shown in the terminal and start chatting with the agent.

### Option 2: Run from the terminal

```bash
uv run adk run research_agent
```

## Smoke Test

Run the basic test to confirm the agent starts and responds:

```bash
uv run python test_agent_smoke.py
```

## Environment Variables

The project uses:

- GOOGLE_API_KEY — your Gemini API key from Google AI Studio
- GOOGLE_GENAI_USE_VERTEXAI — set to FALSE for this local basic setup

## Notes

This version focuses on the core experience of building a working local agent, calling Gemini, and using search grounding. It does not currently target Google Cloud deployment or Vertex AI integration.
