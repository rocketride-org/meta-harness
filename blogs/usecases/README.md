# Use-case code

Every code sample in a RocketRide use-case post comes from a folder here. The post links to its folder, and each code block on the page is copied unchanged from a file in that folder, so you can run exactly what you read.

## Layout

One folder per post, named with the post's slug (see [../README.md](../README.md)):

```
usecases/
  <slug>/
    README.md        what it does and how to run it
    agent.pipe       the RocketRide pipeline, when the post uses one
    ...              any other file the post shows
```

## Rules

- The code on the page and the files in the folder match. Change them together.
- No secrets in the folder. Keys come from environment variables, as in [`examples/two-agents`](../../examples/two-agents).
- Posts link to the folder on `main`: `https://github.com/rocketride-org/meta-harness/tree/main/blogs/usecases/<slug>`
