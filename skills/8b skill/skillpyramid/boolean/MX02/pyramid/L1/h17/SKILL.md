---
name: mx-mx02-h17
description: |
  Determines email priority using executive sender (e) and deadline (d) as primary factors, delegating to priority-determinant-e-d for evaluation.
---

# Priority Determination (H17)

## Purpose
Evaluates email priority by leveraging the executive sender (e) and deadline (d) as primary determinants, delegating to the priority-determinant-e-d skill for structured evaluation.

## When to Use
- Emails requiring priority classification based on executive sender (e) or deadline (d)
- When other conditions (a, b, c, f) are secondary or context-dependent

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
[reuse skill: priority-determinant-e-d | when: executive (e) or deadline (d) | provides: priority level (P0-P3)]

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate reuse of priority-determinant-e-d skill for structured evaluation

## Constraints / Guardrails
- Prioritizes e/d over other conditions as per priority-determinant-e-d logic
- Assumes proper context for a, b, c, f when required by the delegated skill
- Does not handle standalone service failure (a) or customer impact (b) triggers

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
