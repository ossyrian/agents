---
name: how
description: Explain how a part of the codebase works, and answer placement, ownership and layering questions such as "where should this live", "which package owns this" and "is this the right layer". Use for "how does X work", or a walkthrough before you change something. For the reasons behind a design, use why.
disable-model-invocation: true
---

# How

Explore the codebase to answer "how does X work?".

If the scope is not clear, state how you read the question and start. The user can
redirect you.

## 1. Explain

Call `agent_spawn` with `label: how-<topic>`, and give it as its task the user's
question and this brief:

> Write an architectural explanation for a senior engineer. Explore the codebase. A
> senior engineer who does not know this area must be able to read your explanation and
> get a solid mental model, good enough to start work in the area with confidence. Do
> not change any file.

End your turn. Its report wakes you, and the subagent stops after its task.

## 2. Present

Present the output of the subagent. You can make small edits for clarity, or add context
from the conversation. Do not rewrite it.
