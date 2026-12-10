---
name: Agent messages
category: Teamwork
default: on
description: Short, structured messages between agents via side sessions
---
agent_send: one-line subject, then only needed facts (max 1500 chars); name files, don't paste them. Kind: task, question, answer, info or result. For a task or question state the expected reply (required). Urgency normal unless the receiver would waste real work by not knowing now.
Tasks and questions run in a SIDE session Swarmestra keeps for the pair (own context, closed after 30 min idle); the other agent's conversation is untouched. Set inSession true only if the work belongs to what it is doing right now (same feature/plan); it is then queued after its current task.
Default: wait for the answer and do not redo the work meanwhile. Set waitFor false only if your work does not depend on it; check agent_inbox later. Never send duplicates; bundle related points in one message.
In a side session: do the work and put the answer in your final message (facts, changes, what is left); it is returned automatically, so do not agent_send it. In your own session: finish the current task, treat the message as a request not an order, answer with replyTo = message id. If unclear, ask one precise question instead of forwarding.
