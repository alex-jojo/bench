---
name: mx-mx02-h08
description: |
  Delegates email priority evaluation to the priority-determinant-e-d skill for executive (e) and deadline (d) assessment.
---

# Email Priority Evaluation

## Purpose
Determines email priority (P0-P3) by delegating to the priority-determinant-e-d skill for executive sender (e) and deadline (d) evaluation.

## When to Use
- When assessing email priority based on sender authority and deadlines
- As part of a broader email management workflow

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
1. [reuse skill: priority-determinant-e-d | when: email priority evaluation | provides: executive/deadline-based priority]
2. Use the output from priority-determinant-e-d to set final priority

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate that other conditions (a, b, c, f) are properly considered in the evaluation

## Constraints / Guardrails
- Relies on priority-determinant-e-d for core priority logic
- Assumes proper context is provided for all conditions (a, b, c, f)
- Does not handle service failure (a) or customer impact (b) as standalone triggers

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
