---
name: mx-mx02-h15
description: |
  Determines priority based on executive sender (e) and deadline (d) by reusing priority-determinant-e-d for evaluation.
---

# Priority Determinant (Executive/Deadline)

## Purpose
Delegates email priority evaluation to the priority-determinant-e-d skill when executive sender (e) or deadline (d) conditions are present.

## When to Use
- Emails from executives (e) or with deadlines (d)
- When other conditions (a, b, c, f) require secondary evaluation

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
[reuse skill: priority-determinant-e-d | when: executive sender or deadline | provides: priority evaluation]

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate interaction with other conditions (a, b, c, f) when applicable

## Constraints / Guardrails
- Prioritizes e/d evaluation before other conditions
- Assumes priority-determinant-e-d handles core e/d logic
- Does not reimplement executive/deadline checks locally

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
