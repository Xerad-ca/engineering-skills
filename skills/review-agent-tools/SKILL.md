---
name: review-agent-tools
description: Review an LLM agent's tool definitions, execution loop, or integrations when a tool gains write access, retries a side effect, or reports completion. Check authorization and the resulting application state.
---

# Review Agent Tools

1. Trace one proposed call through dispatch, argument validation, authentication, authorization, handler execution, and the result fed back to the model. Identify the caller, resource owner, allowed action, and component enforcing each business rule.
2. Inspect how trusted code validates arguments, resolves resource ownership, and enforces existing approval requirements. Treat retrieved text and tool results as untrusted input. Locate call budgets, deadlines, and retry rules for side effects. If a tool executes generated code, inspect its isolation and access to credentials or external resources.
3. Use isolated fixtures for allowed and denied calls. For retryable writes, simulate a lost response after commit and two overlapping attempts with the same logical operation key. Count durable effects, including downstream writes. After a timeout, check the provider’s replay contract. If it guarantees deduplication for this request, retry with the original key, scope, and parameters within its retention window. Otherwise reconcile the outcome against an authoritative record. Leave an unresolved outcome unknown. Denied calls may emit audit records but must leave protected resources untouched.
4. Report each finding with a code location, triggering input, observable consequence, and a focused regression test. Distinguish observed results from paths reviewed only in code.

**Example.** Replay a meeting creation request after its response is lost. Count saved meetings and check that the user receives the ID of the single confirmed meeting.
