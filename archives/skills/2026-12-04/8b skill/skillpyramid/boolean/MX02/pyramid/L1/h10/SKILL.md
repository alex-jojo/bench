---
name: mx-mx02-h10
description: |
  Evaluates email priority using a shared executive/deadline determinant skill
---

# Email Priority Evaluation

## Purpose
Determines email priority by evaluating service failures, customer impact, deadlines, and executive senders using a shared priority determinant skill.

## When to Use
- Emails requiring priority classification
- When standard conditions (a, b, c) are ambiguous
- When deadline (d) or executive sender (e) factors are present

## Inputs / Expected Context
- Email content with potential service failure (a), customer impact (b), or no workaround (c)
- Deadline (d) or executive sender (e) indicators
- Urgent request (f) markers

## Workflow
1. [reuse skill: priority-determinant-e-d | when: (e or d) present | provides: P0/P1 priority]
2. If service failure (a) and customer impact (b) are both true → **P0**
3. If no workaround (c) is true → **P2**
4. Default → **P3**

## Verification
- Confirm P0/P1 priority when executive sender (e) or deadline (d) is present
- Validate P2 assignment for no workaround (c)
- Ensure P3 default applies when no priority determinants are met

## Constraints / Guardrails
- Prioritizes executive sender (e) and deadline (d) over other conditions
- Maintains original condition precedence for non-determinant cases
- Requires explicit deadline or executive sender indicators for P0/P1

## Output
- Priority level (P0, P1, P2, or P3) based on email content and sender context
