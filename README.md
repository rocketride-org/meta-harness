# Meta-harness

A **meta-harness** is the software control layer above agent harnesses: it builds, selects, configures or orchestrates them, across the full path from input to outcome. **RocketRide** is an open source AI meta-harness with an enterprise-grade runtime built on C++, for companies and pro-builders building durable AI at production scale.

This repository is a runnable meta-harness starter built on [RocketRide](https://github.com/rocketride-org/rocketride-server), plus a short guide to what a meta-harness is and which open source ones exist.

- **Run one:** two agents on two different model providers, one delegating to the other, in about five minutes. [Jump to it](#run-a-meta-harness-in-five-minutes)
- **Understand it:** [What is a meta-harness?](docs/what-is-a-meta-harness.md) · [Do you need one?](docs/choosing-one.md) · [FAQ](docs/faq.md)
- **Compare:** [open source meta-harnesses](#open-source-meta-harnesses), kept as data in [`projects.yaml`](projects.yaml)

---

## The three layers

| Layer | What it is | Examples |
|---|---|---|
| **Model** | Takes text, images or audio and returns an answer. | GPT, Claude, Gemini, Llama |
| **Agent harness** | The code around one model that turns it into a working agent: loop, model adapter, tools, session log, sandbox. | Claude Code, Codex, a hand-written agent loop |
| **Meta-harness** | The control layer above several harnesses and the steps around them: models, retrieval, code, data. | RocketRide, Omnigent |

```mermaid
flowchart TB
    MH["Meta-harness: configures, orchestrates, traces, versions"]
    MH --> A1["Agent A (CrewAI)"]
    MH --> A2["Agent B (LangChain)"]
    MH --> A3["Agent C (RocketRide agent)"]
    MH --> S["Non-agent steps: OCR, extraction, retrieval, code"]
    A1 --- M1["Model 1"]
    A2 --- M2["Model 2"]
    A3 --- M3["Model 3"]
```

"Meta-harness" has two meanings. A **harness of harnesses** runs and governs several agents while they work (RocketRide, Omnigent). A **harness optimizer** rewrites one harness to make it score better on a task (Stanford's Meta-Harness). More in [docs/what-is-a-meta-harness.md](docs/what-is-a-meta-harness.md).

## Run a meta-harness in five minutes

The example in [`examples/two-agents`](examples/two-agents) runs an orchestrator agent on OpenAI GPT-4o that delegates web research to a second agent on Anthropic Claude. Each agent has its own model, memory and tools; the research agent is wired to the orchestrator as a tool.

You need Docker, Python 3.10+, and an OpenAI and an Anthropic API key.

```bash
# 1. Start the RocketRide engine (self-hosted)
docker run -d --name rocketride-engine --platform linux/amd64 \
  -p 127.0.0.1:5565:5565 -v rocketride-data:/opt/data --restart unless-stopped \
  -e ROCKETRIDE_APIKEY=rr_local -e ROCKETRIDE_URI=ws://127.0.0.1:5565 \
  ghcr.io/rocketride-org/rocketride-engine:latest

# 2. Install the client and point it at the engine
python -m venv .venv && source .venv/bin/activate
pip install rocketride
export ROCKETRIDE_URI=ws://localhost:5565 ROCKETRIDE_APIKEY=rr_local
export ROCKETRIDE_OPENAI_KEY=sk-... ROCKETRIDE_ANTHROPIC_KEY=sk-ant-...

# 3. Check the agent file, then ask it a question
cd examples/two-agents
rocketride validate agent.pipe
python ask.py "What changed in the latest MCP specification?"
```

What to look at, and how to swap a model or replay the run: [examples/two-agents/README.md](examples/two-agents/README.md).

### Or let a coding agent drive it

RocketRide's engine has a built-in MCP server with 33 tools to list components, validate, run, deploy and replay agents.

```bash
# Self-hosted engine from step 1
claude mcp add --transport http rocketride-local http://localhost:5565/mcp --header "Authorization: Bearer rr_local"

# Or RocketRide Cloud (finish sign-in with /mcp in Claude Code)
claude mcp add --transport http rocketride --scope user https://api.rocketride.ai/mcp
```

Then ask: "Run examples/two-agents/agent.pipe on RocketRide and show me the trace."

## What RocketRide adds as a meta-harness

| | |
|---|---|
| Agents from five families in one file | RocketRide's own agent, CrewAI (including a manager with subagents), LangChain, LlamaIndex, Deep Agents |
| Agents call agents | Every agent is also a tool (`run_agent`), so a parent delegates to a specialist like any other tool call |
| Any model per agent | 16 model providers plus any OpenAI-compatible endpoint; swapping a model is a config change |
| Tools | 36 tool components, plus an MCP client for any external MCP server |
| Replay | Every run is recorded; replay a finished run step by step from the SDK or MCP |
| Tokens | LLM input, output and cache tokens per run and per model |
| Versions | Each deploy is a numbered version; roll back by pointing at an earlier one; `rocketride diff` shows what changed |
| Where it runs | Self-hosted (Docker, Helm) or RocketRide Cloud; MIT licensed |

## Open source meta-harnesses

Public projects that call themselves a meta-harness or do one of the four jobs (build, select, configure, orchestrate). Stars read from GitHub on December 4, 2026. Source data: [`projects.yaml`](projects.yaml). Corrections and additions: [CONTRIBUTING.md](CONTRIBUTING.md).

| Project | Kind | Jobs | Scope | Stars | License |
|---|---|---|---|---|---|
| [RocketRide](https://github.com/rocketride-org/rocketride-server) | Harness of harnesses | Configure, orchestrate | Agents from five agent families, non-agent AI steps, code and data; self-hosted or cloud | 19.9k | MIT |
| [Omnigent](https://github.com/omnigent-ai/omnigent) | Harness of harnesses | Configure, orchestrate | Coding agents and agent SDKs side by side, with policies, spend caps and sandboxing | 11.7k | Apache-2.0 |
| [Stanford Meta-Harness](https://github.com/stanford-iris-lab/meta-harness) | Harness optimizer | Build, select | Searches for a better harness for one task (research code) | 1.8k | MIT |
| [ruvnet/metaharness](https://github.com/ruvnet/metaharness) | Harness generator | Build | Scaffolds a project-specific harness you then own | 0.8k | MIT |
| [SuperagenticAI/metaharness](https://github.com/SuperagenticAI/metaharness) | Harness optimizer | Build, select | One coding-agent harness, based on the Stanford work | 0.2k | FSL-1.1-ALv2 |
| [SaehwanPark/meta-harness](https://github.com/SaehwanPark/meta-harness) | Workflow design | Build | Reusable specialist skills and handoff artifacts across coding agents | 0.1k | Apache-2.0 |

## Limits worth knowing

RocketRide re-runs a crashed run rather than resuming it, has no spend budgets or cost caps, and connects Claude Code, Codex and Cursor as MCP clients rather than running them as agents. Traces are off by default for SDK runs. Details in [examples/two-agents/README.md](examples/two-agents/README.md#limits).

## Links

- RocketRide: [GitHub](https://github.com/rocketride-org/rocketride-server) · [Docs](https://docs.rocketride.ai) · [Cloud](https://cloud.rocketride.ai)
- [Agentic AI Foundation taxonomy](https://aaif.github.io/ws-taxonomy-landscape/taxonomy/), which this definition follows
- [Meta-Harness: end-to-end optimization of model harnesses](https://arxiv.org/abs/2603.28052) (Stanford)

## License and citation

Code is MIT; the text in this repository is CC BY 4.0, so you can quote and adapt it with attribution. To cite this repository, use the "Cite this repository" button ([CITATION.cff](CITATION.cff)). Maintained by RocketRide; the comparison is our reading of each project's public repository and may lag their releases.
