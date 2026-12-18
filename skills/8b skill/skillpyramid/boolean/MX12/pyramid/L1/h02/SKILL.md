---
name: mx-mx12-h02
description: |
  Prioritizes P0 when an email explicitly states no workaround (c = true), delegating to shared condition evaluation logic.
---

# MX-mx12-h02: No Workaround Priority Rule

## Purpose
Assigns P0 priority when an email explicitly states no workaround (c = true), delegating to shared condition evaluation logic.

## When to Use
When evaluating email priority and the email explicitly states no workaround (c = true).

## Inputs / Expected Context
- c: No workaround available (explicitly stated in the email)

## Workflow
1. [reuse skill: evaluate-condition-1 | when: c = true | provides: P0 priority determination]
2. If condition 1 ((a AND b) OR c) is true, assign P0 priority
3. If c is true but condition 1 evaluation returns false, prioritize P0 immediately

## Verification
Confirm P0 is assigned when c = true, regardless of other conditions. Validate delegation to shared evaluation logic.

## Constraints / Guardrails
- Must be used only when c is explicitly stated
- Delegates to shared condition evaluation logic (evaluate-condition-1)
- Overrides deadlines (d) and other conditions when c = true

## Output
P0 priority when no workaround (c = true) is explicitly stated in the email
