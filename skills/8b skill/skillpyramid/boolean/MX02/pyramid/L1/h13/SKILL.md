---
name: mx-mx02-h13
description: |
  Determines email priority using the shared executive/deadline priority logic with task-specific mappings.
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by reusing the shared executive sender (e) and deadline (d) priority logic, with task-specific priority mappings for P0/P1/P2/P3.

## When to Use
- Emails requiring priority evaluation based on executive sender (e) or deadline (d)
- When task-specific priority mappings (P0/P1/P2/P3) need to be applied after shared logic

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Task-specific priority mappings (P0/P1/P2/P3)
- Other conditions (a, b, c, f) as needed

## Workflow
1. [reuse skill: priority-determinant-e-d | when: email contains e or d | provides: P0/P1/P2/P3]
2. Apply task-specific priority mappings:
   - If P0: Escalate immediately
   - If P1: Address within 24 hours
   - If P2: Schedule for next review cycle
   - If P3: Add to routine monitoring

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate task-specific mappings override shared logic when applicable

## Constraints / Guardrails
- Depends on accurate detection of executive sender (e) and deadline (d)
- Task-specific mappings must be defined in the calling context
- Does not handle service failure (a) or customer impact (b) as standalone triggers

## Output
- Priority level (P0, P1, P2, or P3) with task-specific action instructions
