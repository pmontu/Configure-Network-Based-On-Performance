# Scalable Agent-Oriented LLM Playground with DAG-Based Configuration and API Integration

A **single UI** enables creating and configuring **CrewAI agents as DAGs**, exposing APIs, and scaling from **one source code base to multiple load-balanced instances**.  

The system provides an **LLM playground** where users can define a **prompt context** and configure workflows through a **directed acyclic graph (DAG)**. The architecture runs on a **single database-connected codebase** and is exposed through an **API gateway**, while **load balancing** ensures scalability by spawning multiple microservice instances as needed.  

Through the **user interface**, agents are **visualized as a DAG**, allowing users to **create, configure, and edit agents directly**. The platform also supports **multiple DAGs**, each with its own **entry point** that can be exposed for integration and **Q&A-style interactions**.  

Each **agent** can be equipped with **skills and toolsets**, such as APIs, and can **inherit planning prompts** that guide their behavior. Depending on the context, agents may invoke a **single tool**, **multiple tools with best-answer selection**, or even **all available agents with answer summarization**. However, in some cases, the process may **produce no answer or timeout** if responses are delayed or unavailable.  

---

## Key Features

- A single UI enables creating and configuring CrewAI agents as DAGs, exposing APIs, and scaling from one source code base to multiple load-balanced instances.

### Single User Interface
- A unified UI for creating and configuring agents in CrewAI.  
- Creating an agent should directly open the configuration interface.  

### Configuration Options
- Select the parent agent.  
- Define the call flow.  
- Set the prompt context.  
- Specify additional parameters (e.g., files needed for summarization).  

### Publishing
- Once published, the agent should expose an API.  

### Architecture
- Configuration should be visualized as a **directed acyclic graph (DAG)**, with agents communicating through an **API gateway**.  
- Deployment via APIs, with a single source code base but multiple instances for scaling managed by a **load balancer**.  

---

## LLM Playground Components

- LLM Playground  
- Prompt Context  
- Directed Acyclic Graph (DAG) for configuration  
- API Gateway  
- Load Balancing  
- Single Source Code connected to a database  
- Spawning Multiple Instances for load balancing the microservice  

---

## User Interface Features

- **DAG of Existing Agents**: The user interface should display a visual representation of existing agents as a DAG.  
- **Create Agent Option**: Option to create a new agent, with parameters similar to the existing configuration process.  
- **Edit Agent Option**: When an agent is clicked, an option should be available to edit its configuration.  

---

## Multi-DAG Support

- **Multiple DAGs**: The UI should support the creation of multiple DAGs.  
- **Entry Point**: Each DAG should have an exposed entry point.  
- **Q&A Interaction**: The interface should allow Q&A interactions for each DAG.  

---

## Agent Behavior

- **Agent Skills and Toolsets**: Each agent may have specific skills or toolsets, including API calls.  
- **Planning Prompt Inheritance**: Agents may inherit a planning prompt that dictates their behavior:  
  - **Single Tool/Skill Invocation**: The agent invokes only one specific tool or skill.  
  - **Multiple Tools/Skills Invocation**: The agent invokes several tools or skills and selects the best answer.  
  - **All Agents Invocation**: The agent invokes all relevant agents and summarizes the answer.  
- **Outcome**: This process may result in no answer or a timeout if the response is not received in time.  
