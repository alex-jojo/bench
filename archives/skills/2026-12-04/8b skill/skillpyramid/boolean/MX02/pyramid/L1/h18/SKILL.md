---
name: mx-mx02-h18
description: |
  Evaluates email priority by delegating to the priority-determinant-e-d skill for executive sender (e) and deadline (d) evaluation.
---

# MX-mx02-h18 Email Priority Evaluation

## Purpose
Determines email priority by delegating to the priority-determinant-e-d skill to evaluate executive sender (e) and deadline (d) as primary factors.

## When to Use
- Emails from executives (e) or with deadlines (d)
- When priority logic depends on executive urgency or time-sensitive requirements

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
1. [reuse skill: priority-determinant-e-d | when: executive sender (e) or deadline (d) | provides: priority based on e/d precedence]
2. Use the output from priority-determinant-e-d to finalize priority level

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate delegation to priority-determinant-e-d skill

## Constraints / Guardrails
- Relies on priority-determinant-e-d for condition evaluation
- Does not handle service failure (a) or customer impact (b) as standalone triggers
- Assumes e/d are evaluated before other conditions in the priority logic

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
