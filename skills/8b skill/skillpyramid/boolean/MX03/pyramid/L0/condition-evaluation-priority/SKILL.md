---
name: condition-evaluation-priority
description: |
  Determines email priority based on condition evaluation order and priority mapping (P0-P3)
---

# Condition Evaluation Priority

## Purpose
Assigns priority levels (P0-P3) to emails based on a predefined condition evaluation order and mapping logic.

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
1. Check if **a** (service failure) is true → Assign **P0**
2. Else, check if **(b ∧ c) ∨ d** (customer impact + no workaround or deadline) is true → Assign **P1**
3. Else, check if **e ∨ f** (executive sender or urgent request) is true → Assign **P2**
4. Else, default to **P3**

## Verification
Confirm priority aligns with the first true condition in the evaluation order. Ensure P3 is used only when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → (b ∧ c) ∨ d → e ∨ f).
- No condition overrides another once a higher-priority condition is met.
- Deadline (d) and no workaround (c) are treated as separate factors in condition 2.

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition.
