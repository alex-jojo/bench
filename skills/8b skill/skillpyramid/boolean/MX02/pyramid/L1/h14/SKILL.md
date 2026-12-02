---
name: mx-mx02-h14
description: |
  Evaluates email priority using executive sender (e) and deadline (d) as primary factors, delegating logic to a shared skill.
---

# Email Priority Evaluation (Executive/Deadline)

## Purpose
Determines email priority by evaluating executive sender (e) and deadline (d) using a shared priority-determinant skill.

## When to Use
- Emails from executives (e) or with deadlines (d)
- When other conditions (a, b, c, f) are ambiguous or conflicting

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
[reuse skill: priority-determinant-e-d | when: email priority evaluation | provides: executive/deadline priority logic]

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate overrides of other conditions (a, b, c, f) when applicable

## Constraints / Guardrails
- Prioritizes e/d over other conditions in the evaluation order
- Assumes e/d are evaluated before other conditions in the priority logic

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
