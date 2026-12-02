---
name: mx-mx02-h12
description: |
  Evaluates email priority using the shared priority-determinant-e-d skill for executive senders and deadlines
---

# Email Priority Evaluation

## Purpose
Determines email priority by delegating to the shared priority-determinant-e-d skill when both executive sender (e) and deadline (d) conditions are met.

## When to Use
- Emails with both executive sender (e) and deadline (d) conditions
- When priority evaluation requires shared logic from priority-determinant-e-d

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
1. **Check for executive sender (e)** and **deadline (d)** simultaneously
2. [reuse skill: priority-determinant-e-d | when: d and e | provides: priority evaluation]
3. Use the shared skill's output to determine final priority

## Verification
- Confirm priority aligns with shared skill's evaluation of e/d combination
- Validate delegation to priority-determinant-e-d when both conditions are true

## Constraints / Guardrails
- Only triggers shared skill for simultaneous e/d conditions
- Preserves original workflow for other priority-determining factors

## Output
- Priority level (P0, P1, P2, or P3) based on shared skill evaluation
