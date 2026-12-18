---
name: mx-mx03-h11
description: |
  Skill for prioritizing emails based on condition-evaluation-priority logic
---

**Skill:**  
[reuse skill: condition-evaluation-priority | when: email priority evaluation | provides: P0-P3 priority assignment]

## Purpose
Prioritize emails using the shared condition-evaluation logic from `condition-evaluation-priority`.

## When to Use
When determining email urgency based on service failures, customer impact, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- a (service failure)
- b (customer business affected)
- c (no workaround)
- d (deadline)
- e (executive sender)
- f (urgent request)

## Workflow
1. Evaluate conditions using the shared logic in `condition-evaluation-priority`.
2. Return the assigned priority (P0-P3) based on the first true condition in the evaluation order.

## Verification
Confirm priority aligns with the shared condition evaluation logic. Ensure P3 is used only when all conditions are false.

## Constraints / Guardrails
- Strictly follow the shared condition evaluation order (a → (b ∧ c) ∨ d → e ∨ f).
- No condition overrides another once a higher-priority condition is met.
- Deadline (d) and no workaround (c) are treated as separate factors in condition 2.

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition.
