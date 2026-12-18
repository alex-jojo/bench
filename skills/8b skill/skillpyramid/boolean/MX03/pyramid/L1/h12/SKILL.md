---
name: mx-mx03-h12
description: |
  Determines email priority by delegating condition evaluation to a shared atomic skill
---

# Email Priority Determination

## Purpose
Assigns priority levels (P0-P3) to emails by evaluating conditions through a shared atomic skill.

## When to Use
When assessing email urgency based on service failure, customer impact, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- a (service failure)
- b (customer business affected)
- c (no workaround)
- d (deadline)
- e (executive sender)
- f (urgent request)

## Workflow
1. Identify relevant conditions from the email content
2. [reuse skill: condition-evaluation-priority | when: conditions identified | provides: priority assignment]
3. Return the assigned priority level

## Verification
Confirm priority aligns with the shared condition evaluation logic. Validate that conditions are evaluated in the correct order (a → (b ∧ c) ∨ d → e ∨ f).

## Constraints / Guardrails
- Must use the shared condition-evaluation-priority skill for priority determination
- Cannot override the evaluation order or priority mapping defined in the shared skill
- Preserves the original workflow's dependency on condition truth values

## Output
Priority level (P0, P1, P2, or P3) based on the shared evaluation logic
