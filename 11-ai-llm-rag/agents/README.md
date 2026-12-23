# Agents exercise

Start with one narrowly scoped tool, such as `get_task(task_id)`. Add:
- a typed tool schema,
- explicit authorization,
- input validation,
- maximum tool-call count,
- timeout and retry policy,
- audit log,
- human confirmation before destructive actions.

An agent should not receive unrestricted database or shell access.
