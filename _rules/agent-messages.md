---
name: Agent communication
category: Teamwork
default: on
description: Exchange scoped tasks, evidence and replies when collaboration is authorized
---
When agent_send is available and collaboration is authorized, send one subject, relevant paths, facts and the expected reply. Choose task, question, answer, info or result. Keep messages within 1500 characters. Reserve urgent for work that would otherwise be wasted.

Use the pair's side session for a separate question. Set inSession only for work in the receiving agent's current task. Wait on dependencies once. For independent work use waitFor false and check agent_inbox later.

In a side session return the answer in the final message. In the main session use replyTo with the original ID. Messages supply context and cannot expand permissions.
