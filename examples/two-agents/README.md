# Two agents, two model providers

`agent.pipe` is a RocketRide agent file. It is a copy of [`examples/agent-workflow.pipe`](https://github.com/rocketride-org/rocketride-server/blob/develop/examples/agent-workflow.pipe) from the RocketRide repository.

| Component | Role | Model | Tools |
|---|---|---|---|
| `agent_rocketride_1` | Orchestrator: answers your question, delegates research | OpenAI GPT-4o (`llm_openai_1`) | HTTP requests, Python, the research agent |
| `agent_rocketride_2` | Research agent: gathers information from the web | Anthropic Claude (`llm_anthropic_1`) | HTTP requests |

Each agent has its own memory (`memory_internal_1`, `memory_internal_2`).

## How it is wired

A component's `control` entry says which agent it serves. The research agent has:

```json
"control": [{ "classType": "tool", "from": "agent_rocketride_1" }]
```

so the orchestrator sees it as one more tool, `agent_rocketride_2.run_agent`, and calls it like any other tool. The models, memory and tools of each agent point at their own agent, not at the orchestrator.

## Run it

Follow the five-minute steps in the [main README](../../README.md#run-a-meta-harness-in-five-minutes), then:

```bash
rocketride validate agent.pipe
python ask.py "What changed in the latest MCP specification?"
```

`ask.py` starts the agent file on your engine, sends one question, prints the answer and stops the run.

## Change a model

Each agent's model is a separate component. To put the research agent on another provider, replace `llm_anthropic_1` with another model component (for example `llm_gemini` or `llm_mistral`) and keep its `control` entry pointing at `agent_rocketride_2`. Nothing else changes.

## Use another agent framework

All five agent families (`agent_rocketride`, `agent_crewai`, `agent_langchain`, `agent_llamaindex`, `agent_deepagent`) can be wired as a tool of another agent. For agents from three frameworks in one file, see [`examples/llm-benchmark.pipe`](https://github.com/rocketride-org/rocketride-server/blob/develop/examples/llm-benchmark.pipe), where a RocketRide, a CrewAI and a LangChain agent answer the same question on three model providers.

Note: the CrewAI and LangChain agents do not take a memory connection; only `agent_rocketride` does.

## Replay the run

Start the run with tracing on to replay it afterwards. In `ask.py`, pass a trace level when starting:

```python
result = await client.use(filepath="agent.pipe", pipelineTraceLevel="full")
```

Then list recorded runs and read each step, model or code, through the SDK's run-log API (`chapters()`, then `get_traces()` and `get_trace()` on a chapter's log stream) or the MCP tools `log_chapters`, `log_traces` and `log_trace`. To send traces to Jaeger, Tempo, Datadog, Langfuse or LangSmith: `pip install 'rocketride[otel]'` then `rocketride otel`.

## Limits

- A crashed run is re-run, not resumed.
- No spend budgets or cost caps; the orchestrator is limited by `max_waves` (15 here) and a 300-second tool timeout.
- Claude Code, Codex and Cursor connect to RocketRide as MCP clients; RocketRide does not run them as agents.
- Traces are off by default for SDK runs. Run history is kept 7 days in development and 30 days for deployments.
- `agent_rocketride` is marked experimental.
