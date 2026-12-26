---
name: mx-mx02-h19
description: |
  Evaluates email priority by leveraging the shared logic of executive sender (e) and deadline (d) through the priority-determinant-e-d skill.
---

# Email Priority Evaluation (Executive/Deadline)

## Purpose
Determines email priority by leveraging the shared logic of executive sender (e) and deadline (d) through the priority-determinant-e-d skill.

## When to Use
- Emails from executives (e)
- Emails with explicit deadlines (d)
- When other conditions (a, b, c, f) are ambiguous or conflicting

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
1. [reuse skill: priority-determinant-e-d | when: executive sender (e) or deadline (d) | provides: priority level]
2. Use the output from priority-determinant-e-d to finalize the priority

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate overrides of other conditions (a, b, c, f) when applicable

## Constraints / Guardrails
- Prioritizes e/d over other conditions in the evaluation order
- Assumes e/d are evaluated before other conditions in the priority logic

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
