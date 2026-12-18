---
name: mx-mx03-h16
description: |
  Determines email priority by delegating to condition-evaluation-priority skill
---

# Email Priority Determination

## Purpose
Assigns priority levels (P0-P3) to emails by reusing the shared condition evaluation logic.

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
[reuse skill: condition-evaluation-priority | when: email conditions are present | provides: priority mapping]
1. Evaluate conditions using the shared priority logic
2. Return the assigned priority level (P0, P1, P2, or P3)

## Verification
Confirm priority aligns with the shared condition evaluation order. Ensure P3 is used only when all conditions are false.

## Constraints / Guardrails
- Delegates to the canonical condition-evaluation-priority skill
- Maintains strict condition evaluation order (a → (b ∧ c) ∨ d → e ∨ f)
- No condition overrides another once a higher-priority condition is met

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition
