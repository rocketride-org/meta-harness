# Do you need a meta-harness, and which one?

## Three questions

1. **Can a bad answer come from a step that is not an agent?** If a parser, an extraction model or a stale index can change what an agent receives, a meta-harness helps you see and fix it. If your whole app is one agent and its tools, you do not need one.
2. **What does swapping a model or framework cost?** If it means editing the code around the agent, you have a harness. If it means picking a different component, you have a meta-harness.
3. **What does a bad change cost once it is live?** If customers or other teams depend on your agents, you want each change to be a version you can diff and roll back.

One agent in one framework does not need a meta-harness. Several agents, or one agent with models, retrieval and a database around it, usually does.

## Which kind fits your job

| Your goal | Look at |
|---|---|
| Improve one agent's harness automatically on a benchmark | [Stanford Meta-Harness](https://github.com/stanford-iris-lab/meta-harness), [SuperagenticAI/metaharness](https://github.com/SuperagenticAI/metaharness) |
| Generate a harness for your repository, then own it | [ruvnet/metaharness](https://github.com/ruvnet/metaharness) |
| Run several coding agents side by side under one policy | [Omnigent](https://github.com/omnigent-ai/omnigent) |
| Run agents from different frameworks together with the models, code and data around them, self-hosted or in the cloud | [RocketRide](https://github.com/rocketride-org/rocketride-server) |

## A quick test

Change one thing in your own agent setup, such as a field name or a model, and time how long it takes to find where the output changed. If you cannot say which step a bad answer came from, you have outgrown a single harness.
