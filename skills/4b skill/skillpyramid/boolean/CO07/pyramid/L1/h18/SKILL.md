---
name: CO-co07-h18
description: |
  Determines the team for a file path by delegating to the shared `path-team-determination` skill for consistent analysis.
---

# CO-co07-h18

## Purpose
Delegates file path team determination to the shared `path-team-determination` skill for consistent analysis.

## When to Use
- When resolving team ownership for file paths in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`).

## Workflow
[reuse skill: path-team-determination | when: analyzing file path | provides: team determination]
The skill delegates the team determination process to the shared implementation, ensuring consistent evaluation of conditions in the specified order.

## Verification
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).
- Test with `sdk/src/payments/v1/models/refund.py` (should return `@example/payments`).
- Test with `sdk/tests/orders/v1/custom/models/test_dispatch.py` (should return `@example/core`).

## Constraints / Guardrails
- Delegates to the shared skill for consistent condition evaluation.
- Maintains the required order of condition checks (a → b → c → d → e → default).
- Does not modify the logic or output of the shared skill.

## Output
The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
