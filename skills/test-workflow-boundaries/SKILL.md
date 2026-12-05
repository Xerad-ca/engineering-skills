---
name: test-workflow-boundaries
description: Design or review regression tests when a change crosses an API, adapter, database, background job, or public route. Use when local tests pass but users observe incorrect behavior.
---

# Test Workflow Boundaries

1. Write the acceptance criterion as an observable outcome. Identify the caller, inputs, side effects, and final state. Trace where the failing value or decision crosses a boundary.
2. Exercise the smallest real boundary that can expose the fault. Use a unit test for a business rule, a component integration test for field or transaction mismatches, and a request through the running server or public proxy for port and routing failures. Check important outputs, persisted state and side effects. Run state-changing tests in an isolated fixture. Substitute unrelated external calls.
3. Include the failure case that would distinguish a correct implementation from a plausible broken one. For retries, simulate a lost response after the write commits and repeat the same operation. For invariant violations, use generated or parameterized cases. Use tiny deterministic models for tensor or masking properties and representative labeled cases for prediction quality.
4. For a fix, reproduce the failure when feasible, rerun the focused check, then run affected existing tests. Report which boundary was exercised, the assertion that caught the defect, and any path still unverified.

**Example.** Start with a pending test invoice. Let approval commit, discard the response, then retry with the same operation ID. Assert one transition to approved and one approval event. A separate audit entry for each request attempt is valid.
