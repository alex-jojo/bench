---
name: mx-mx02-h05
description: |
  Evaluates email priority using shared executive/deadline logic with explicit P2 override for deadline and urgent request
---

## Purpose
Evaluates email priority based on shared executive (e) and deadline (d) logic, with a specific override for emails with both a deadline (d) and an urgent request (f) to set priority to P2.

## When to Use
- Emails with deadline (d) and urgent request (f) for P2 override
- Emails from executives (e) or with deadlines (d) as per shared logic

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Presence of urgent request (f)
- Other conditions (a, b, c) as needed

## Workflow
1. **Check for deadline (d) and urgent request (f)**: If both are true → **P2**
2. **Otherwise, use shared logic**: [reuse skill: priority-determinant-e-d]
   - If e is true → **P1**
   - If d is true → **P1**
   - If both e and d are true → **P0**
   - Default → **P3**

## Verification
- Confirm priority is P2 when both d and f are present
- Validate shared logic overrides for e and d when applicable

## Constraints / Guardrails
- P2 override takes precedence over shared logic for d and f
- Shared logic prioritizes e/d over other conditions in the evaluation order

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e), deadline (d), and urgent request (f)
