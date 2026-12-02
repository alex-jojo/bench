---
name: mx-mx02-h01
description: |
  Determines priority based on executive sender (e) and deadline (d) using shared logic from priority-determinant-e-d.
---

# Priority Determinant (Executive/Deadline)

## Purpose
Evaluates email priority based on executive sender (e) and deadline (d) using the shared logic from the priority-determinant-e-d skill.

## When to Use
- Emails from executives (e) or with deadlines (d)
- When other conditions (a, b, c, f) are ambiguous or conflicting

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
1. [reuse skill: priority-determinant-e-d | when: e or d | provides: priority based on e/d]
2. Return priority level from shared skill

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate overrides of other conditions (a, b, c, f) when applicable

## Constraints / Guardrails
- Prioritizes e/d over other conditions in the evaluation order
- Assumes e/d are evaluated before other conditions in the priority logic

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
