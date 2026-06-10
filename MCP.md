# Model Context Protocol (MCP) - Learning Notes

## Introduction

The Model Context Protocol (MCP) is an open standard developed by Anthropic that enables AI applications to communicate with external systems in a standardized way.

MCP can be thought of as **"USB for AI"** because it provides a universal protocol through which Large Language Models (LLMs) and AI Agents can access tools, resources, databases, APIs, file systems, and other services.

The protocol helps bridge the gap between AI models and real-world systems by providing a structured client-server architecture.

---

# Why MCP?

Modern AI models have several limitations:

* Knowledge cutoff dates
* No access to real-time information
* No access to private or organizational data
* No ability to perform actions in external systems
* Limited interaction with APIs and services

MCP solves these problems by allowing AI applications to securely access external tools and resources.

Examples:

* Reading files
* Querying databases
* Triggering CI/CD pipelines
* Accessing GitHub repositories
* Creating calendar events
* Sending emails

---

# What is MCP?

MCP stands for:

* **Model** → AI Model / LLM
* **Context** → Information provided to the model
* **Protocol** → A set of communication standards

MCP is a standardized protocol that defines how AI applications communicate with external systems.

The protocol establishes rules for:

* Client-server communication
* Tool discovery
* Resource access
* Prompt sharing
* State management

---

# Core Requirements of MCP

An MCP implementation follows several key principles:

### 1. JSON-RPC Communication

Communication between MCP Clients and MCP Servers must use JSON-RPC 2.0.

### 2. Stateful Connections

MCP sessions maintain state across interactions.

### 3. Standardized Capabilities

MCP Servers expose:

* Resources
* Tools
* Prompts

MCP Clients expose:

* Roots
* Sampling
* Elicitation

---

# MCP Architecture

MCP follows a Client-Server Architecture.

```text
AI Agent / Application
           │
           ▼
      MCP Client
           │
           ▼
     MCP Protocol
           │
           ▼
      MCP Server
           │
           ▼
   External Services
```

Examples of External Services:

* File Systems
* Databases
* GitHub
* Slack
* Calendar Systems
* REST APIs
* Internal Enterprise Tools

---

# MCP Communication Flow

```text
AI Agent
   │
   ▼
MCP Client
   │
   ▼
JSON-RPC Request
   │
   ▼
MCP Server
   │
   ▼
External Service
   │
   ▼
Response
   │
   ▼
AI Agent
```

The MCP Client acts as the intermediary between the AI application and the MCP Server.

---

# MCP Server Primitives

An MCP Server provides three primary building blocks.

## 1. Resources

Resources represent data available to the AI.

Examples:

* Files
* Database Records
* Calendar Events
* Web Pages
* Internal Documents

A Resource typically includes:

* URI
* Name
* Title
* Description

Example:

```json
{
  "uri": "file:///notes/project.md",
  "name": "project_notes",
  "title": "Project Notes",
  "description": "Project documentation"
}
```

---

## 2. Tools

Tools represent executable actions that an AI can perform.

Examples:

* Send Email
* Create Calendar Event
* Trigger Deployment
* Execute Script
* Query Database
* Create GitHub Pull Request

Every Tool should define:

* Name
* Description
* Input Schema
* Output Schema

Example:

```json
{
  "name": "send_email",
  "description": "Send an email",
  "inputSchema": {
    "to": "string",
    "subject": "string",
    "body": "string"
  }
}
```

---

## 3. Prompts

Prompts are reusable templates provided by the MCP Server.

Examples:

* Code Review Prompt
* Incident Analysis Prompt
* Deployment Summary Prompt

Prompts help standardize AI interactions and workflows.

---

# MCP Client Features

The MCP Client provides capabilities back to the MCP Server.

## 1. Roots

Roots define which directories the MCP Server is allowed to access.

Purpose:

* Security
* Controlled file access
* Restricted filesystem visibility

Client Side:

The user explicitly defines which folders can be shared.

Server Side:

```python
context.session.listRoots()
```

This method returns the list of allowed roots.

---

## 2. Sampling

Sometimes a server may need assistance from an LLM.

Instead of directly calling a model, the MCP Server requests help through the MCP Client.

Important principle:

**The Client owns the AI model.**

The Client controls:

* Model selection
* Token limits
* Provider configuration

The Server remains lightweight and focused on business logic.

Example:

```python
context.session.createMessage()
```

The server sends a request to the client, the client interacts with the LLM, and returns the response.

---

## 3. Elicitation

Sometimes the server needs additional information from the user.

Example:

Server:
"Which environment should I deploy to?"

User:
"Production"

Elicitation allows servers to gather missing information before continuing execution.

---

# JSON-RPC 2.0

MCP communication uses JSON-RPC 2.0.

JSON-RPC stands for:

**JSON Remote Procedure Call**

It defines how:

* Requests are sent
* Parameters are passed
* Responses are returned
* Errors are handled

Example Request:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list"
}
```

Example Response:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "tools": []
  }
}
```

---

# MCP Transport Mechanisms

MCP supports multiple transport methods.

## 1. STDIO

STDIO stands for Standard Input / Standard Output.

Communication occurs through local process streams.

```text
Client ⇄ Local MCP Server
```

Best For:

* Local Development
* CLI Tools
* Desktop AI Applications

Advantages:

* Simple setup
* Fast communication
* Ideal for development

---

## 2. HTTP / HTTPS

Communication occurs using traditional request-response patterns.

```text
Client → HTTP Request → MCP Server
```

Best For:

* Remote deployments
* Public services
* Stateless operations

Examples:

* Triggering workflows
* Querying APIs
* Retrieving information

---

## 3. SSE (Server-Sent Events)

SSE creates a persistent connection between the client and server.

```text
Client ⇄ MCP Server
```

Best For:

* Chat applications
* Long-running tasks
* Streaming responses
* Progress updates

Advantages:

* Real-time communication
* Continuous updates
* Better user experience for interactive applications

---

# MCP Inspector

MCP Inspector is a development and debugging tool for MCP Servers.

It allows developers to:

* View available tools
* Inspect resources
* Execute tool calls
* Debug server responses
* Test MCP functionality

It is commonly used while developing and validating MCP implementations.

---

# Real-World MCP Use Cases

## File System Access

* Read files
* Create files
* Modify documents

## GitHub Integration

* Read repositories
* Generate commit messages
* Create pull requests

## Database Access

* Execute queries
* Retrieve records
* Update information

## Web Search

* Access real-time information
* Retrieve live data

## Calendar Management

* Schedule meetings
* Read events
* Manage appointments

## CI/CD Automation

* Trigger deployments
* Run build pipelines
* Monitor release status

## Enterprise Applications

* Internal dashboards
* Knowledge bases
* Ticketing systems
* Custom APIs

---

# Benefits of MCP

## Standardization

Provides a universal interface for AI integrations.

## Separation of Concerns

Server handles business logic.

Client handles AI interactions.

## Extensibility

New tools and resources can be added easily.

## Reduced Hallucinations

AI can access real data instead of relying solely on training knowledge.

## Enhanced Capabilities

Allows AI systems to perform useful actions in external systems.

---

# Key Takeaways

* MCP stands for Model Context Protocol.
* MCP was introduced by Anthropic.
* MCP is often described as "USB for AI".
* MCP follows a Client-Server Architecture.
* MCP communication uses JSON-RPC 2.0.
* MCP Servers expose Resources, Tools, and Prompts.
* MCP Clients provide Roots, Sampling, and Elicitation.
* MCP supports STDIO, HTTP, and SSE transport mechanisms.
* MCP enables AI systems to securely interact with external services and perform real-world tasks.

---

# Learning Resources

* KodeKloud MCP Course
* Official MCP Documentation
* MCP Python SDK Documentation
* Hands-on experimentation with local MCP servers

This document summarizes the concepts learned while building and experimenting with MCP servers using Python and the MCP SDK.
