# Month 5 Project — AI Business Assistant

## Objective
Build a stateful AI agent that fetches database data, answers customer queries, generates reports, calls external APIs, requires human approval before sensitive actions, and logs every action.

## Core Requirements
1. Stateful workflow built with **LangGraph** (`StateGraph` + checkpointing).
2. Tools for database queries, report generation, and external API calls (plus MCP integration).
3. Human-in-the-loop approval before state-changing actions.
4. Tracing, cost/latency monitoring, and automated evals via **Langfuse**, **Ragas**, and **pytest**.
