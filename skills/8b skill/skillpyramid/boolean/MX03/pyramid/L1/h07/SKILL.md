---
name: mx-mx03-h07
description: |
  Determines email priority by reusing condition-evaluation-priority logic for consistent priority mapping
---

# Email Priority Determination

## Purpose
Assigns priority levels (P0-P3) to emails using a shared condition evaluation framework.

## When to Use
When evaluating email urgency based on service failure, customer impact, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- a (service failure)
- b (customer business affected)
- c (no workaround)
- d (deadline)
- e (executive sender)
- f (urgent request)

## Workflow
[reuse skill: condition-evaluation-priority | when: evaluating email urgency | provides: priority mapping logic]
1. Delegates condition evaluation to shared skill for consistent priority mapping
2. Follows strict order: a → (b ∧ c) ∨ d → e ∨ f
3. Defaults to P3 when all conditions are false

## Verification
Confirm priority aligns with the first true condition in the evaluation order. Ensure P3 is used only when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → (b ∧ c) ∨ d → e ∨ f).
- No condition overrides another once a higher-priority condition is met.
- Deadline (d) and no workaround (c) are treated as separate factors in condition 2.

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition.
