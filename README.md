# aiGrunn 2025 - Teaching AI to Hunt for Vulnerabilities
This repository contains the demo code and examples used during my presentation at [aiGrunn 2025](https://aigrunn.org/): _Teaching AI to Hunt for Vulnerabilities_.

## Quick Overview
This repository is intentionally small and focused. Each subproject is a demo that aims to be easy to read and reproduce. The demos are educational, and intented to show the individual components can used in a framework for autonomous penetration tests using Large Language Models (LLMs).

### 0. Agent
Example of a simple agent that combines a language model with a tool the get the weather to create a system that can reason about tasks, can decide to use tools, and iteratively work towards a solution.

### 1. Human-in-the-loop
Example of adding Human-in-the-Loop (HITL) middleware that adds human oversight to agent tools calls.

### 3. Multi-agent
Example of a multi-agent setup using a plan-and-execute style architecture to break a complex objective in multiple specialized agents that work together to solve problems.

### 4. Agentic RAG
Example of adding Retrieval Augmented Generation (RAG) to an agent. It will retrieve and index a blogpost in an in-memory vector store and use RAG to retrieve relevant information.

## Slides
The slides used in the aiGrunn 2025 presentation are included in this repository as a PDF file: ...