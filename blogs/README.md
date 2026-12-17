# Blogs

RocketRide blog posts, kept here as Markdown so each post and the code it points to live in one public place.

## Layout

```
blogs/
  <slug>.md          one file per published post
  usecases/
    <slug>/          the code a use-case post shows, one folder per post
```

## Naming

The slug is the question or heading the post answers, in lowercase words joined by hyphens. A post titled "How do you run two agents on two model providers?" is saved as `how-do-you-run-two-agents-on-two-model-providers.md`.

A use-case post and its code folder share the same slug, so `blogs/<slug>.md` goes with `blogs/usecases/<slug>/`.

## Adding a post

A post is added by pull request to `main` once it is approved and published. The file holds the text as published and a link to where it first appeared.
