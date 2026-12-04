# What is a meta-harness?

A **meta-harness** is the software control layer above agent harnesses. It builds, selects, configures or orchestrates them, and its scope is the full path from input to outcome, including steps that are not agents: models, OCR, retrieval and deterministic code. The definition follows the [Agentic AI Foundation taxonomy](https://aaif.github.io/ws-taxonomy-landscape/taxonomy/).

## What is an agent harness?

An agent harness is the code around a model that turns it into a working agent. LangChain [defines it](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) as "every piece of code, configuration, and execution logic that isn't the model itself." Most harnesses have five parts:

| Part | What it does |
|---|---|
| Agent loop | Calls the model, runs its tool calls, repeats until the agent is done |
| Model adapter | Translates between your code and one provider's API |
| Tool registry | Holds the tools and describes them to the model |
| Session log | Records what the agent did |
| Sandbox | Keeps tool calls away from files and networks they should not touch |

All five serve one agent. A harness records that agent's model and tool calls, and nothing before or after it.

## Two meanings

| Meaning | What it does | Examples |
|---|---|---|
| **Harness of harnesses** | Runs, coordinates and governs several agents or harnesses while they work | RocketRide, Omnigent |
| **Harness optimizer** | An outer loop that rewrites and tests one harness so it scores better on a task | Stanford Meta-Harness, SuperagenticAI/metaharness |

## Four jobs

| Job | What it means | Example |
|---|---|---|
| Build | Writes the harness code for you | ruvnet/metaharness |
| Select | Tries several harness designs on a task, scores them, keeps the best | Stanford Meta-Harness |
| Configure | Sets each agent's model, tools, prompts and limits from one place, so swapping a model is one edit | RocketRide, Omnigent |
| Orchestrate | Runs several agents and the steps between them as one application | RocketRide, Omnigent |

Projects that build or select usually stop at one harness. Projects that configure and orchestrate cover the path from input to outcome.

## Meta-harness vs harness vs framework vs workflow tool

| | Meta-harness | Agent harness | Agent framework | Workflow automation |
|---|---|---|---|---|
| What it is | The control layer above harnesses and the steps around them | The code around one agent's loop | A library for how an agent reasons | A tool that runs steps on triggers |
| What it covers | Agents, non-agent AI steps, code, data | One agent's loop, adapter, tools, log, sandbox | Planning, tool calling, memory | Triggers, integrations, step order |
| What a change looks like | A new version of the whole application | A code edit in one agent | A code edit | An edit to one workflow |
| Swapping an agent's framework | Swap one component | Rewrite the agent | You are replacing it | The agent is one step |
| Examples | RocketRide, Omnigent | Claude Code, Codex, hand-written loops | LangChain, LangGraph, CrewAI, LlamaIndex | n8n, Zapier |

A meta-harness does not replace a framework. It runs agents built with frameworks.

## How RocketRide fits

RocketRide is an open source AI meta-harness with an enterprise-grade runtime built on C++, for companies and pro-builders building durable AI at production scale. It is a harness of harnesses: it configures and orchestrates agents from five agent families (its own agent, CrewAI, LangChain, LlamaIndex and Deep Agents) together with the models, tools and code around them, in one file you can version, deploy and roll back. See the [runnable example](../examples/two-agents).
