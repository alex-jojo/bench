---
name: CO-co07-h04
description: |
  Determines the team for a file path by evaluating conditions in the specified order and delegating to a reusable determination skill.
---

# CO-co07-h04

## Purpose
Identify the correct team for a file path by evaluating conditions in the specified order and delegating to a reusable determination skill.

## When to Use
- When resolving team ownership for file paths in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v1/custom/models/refund.py`).

## Workflow
1. [reuse skill: path-team-determination | when: analyzing file path | provides: team determination]
2. The path-team-determination skill evaluates conditions in the order: a (payments directory), b (tests), c (generated), d (v2), e (models), and default.

## Verification
- Test with `sdk/src/payments/v1/custom/models/refund.py` (should return `@example/payments`).
- Test with `sdk/tests/orders/v1/custom/models/test_dispatch.py` (should return `@example/quality`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → default).
- The default team is only used when none of the conditions are met.
- File extensions do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
