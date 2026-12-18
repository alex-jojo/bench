---
name: mx-mx03-h03
description: |
  Determines email priority when an urgent request (f) is explicitly stated
---

# Urgent Request Priority

## Purpose
Assigns **P0** priority to emails where the sender explicitly requests urgent or immediate action, overriding other conditions.

## When to Use
When evaluating emails that include an explicit request for urgent or immediate action (f), regardless of other factors.

## Inputs / Expected Context
- f (urgent request)
- a (service failure)
- b (customer business affected)
- c (no workaround)
- d (deadline)
- e (executive sender)

## Workflow
[reuse skill: condition-evaluation-priority | when: f is true | provides: priority mapping]
If the email explicitly states urgency (f), invoke the condition-evaluation-priority skill to determine priority. This ensures consistency with the shared evaluation framework while prioritizing explicit urgency requests.

## Verification
Confirm priority is **P0** when f is true, and that other conditions are evaluated only when f is false. Validate that the shared logic handles all condition combinations correctly.

## Constraints / Guardrails
- Only use this skill when f is explicitly present.
- Delegates to condition-evaluation-priority for full condition evaluation when f is false.
- Maintains the shared evaluation order (a → (b ∧ c) ∨ d → e ∨ f) when f is not the trigger.

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition in the evaluation order.
