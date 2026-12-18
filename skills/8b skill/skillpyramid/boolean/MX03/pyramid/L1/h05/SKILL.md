---
name: mx-mx03-h05
description: |
  Determines email priority by reusing condition-evaluation-priority logic
---

# Email Priority Determination

## Purpose
Assigns priority levels (P0-P3) to emails based on condition evaluation using the shared priority logic.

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
[reuse skill: condition-evaluation-priority | when: email conditions are present | provides: priority assignment]
1. Evaluate conditions in order: a → (b ∧ c) ∨ d → e ∨ f
2. Assign priority based on the first true condition:
   - P0 for service failure (a)
   - P1 for customer impact + no workaround (b ∧ c) or deadline (d)
   - P2 for executive sender (e) or urgent request (f)
   - P3 if all conditions are false

## Verification
Confirm priority aligns with the first true condition in the evaluation order. Ensure P3 is used only when all conditions are false.

## Constraints / Guardrails
- Conditions must follow the strict order: a → (b ∧ c) ∨ d → e ∨ f
- No condition overrides another once a higher-priority condition is met
- Deadline (d) and no workaround (c) are treated as separate factors in condition 2

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition
