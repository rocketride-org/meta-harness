# FAQ

**Is a meta-harness only for coding agents?**
No. The best-known ones sit over coding agents, but the idea applies to any application where agents hand work to each other or depend on models, code and data around them: support, finance operations, document processing, data extraction.

**Does a meta-harness replace CrewAI or LangChain?**
No, it runs them. In RocketRide a CrewAI or LangChain agent is one component, writes to the same run log, and can be swapped for another framework's agent.

**Can a meta-harness run several agents at once?**
The ones that orchestrate can. Omnigent runs several coding agents side by side. In RocketRide each run gets its own operating-system process, agents can call other agents as tools, and RocketRide's own agent can run up to eight tool calls at once in one planning step.

**Is a meta-harness the same as Stanford's Meta-Harness?**
Stanford's Meta-Harness is one kind: it builds and selects, searching for a better harness for one task. RocketRide and Omnigent configure and orchestrate harnesses while they run.

**Can a coding agent like Claude Code use a meta-harness?**
Yes, as a client. RocketRide's built-in MCP server lets Claude Code, Cursor or Codex list components, validate, run, deploy and replay agents. RocketRide does not run those coding agents as agents inside an application.

**Is it "meta-harness" or "metaharness"?**
Both spellings are in use. Stanford, SaehwanPark and this repository use "meta-harness"; ruvnet and SuperagenticAI use "metaharness".
