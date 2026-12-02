---
name: priority-determinant-e-d
description: |
  Determines priority based on executive sender (e) and deadline (d) as primary factors, overriding other conditions when applicable.
---

# Priority Determinant (Executive/Deadline)

## Purpose
Evaluates email priority based on executive sender (e) and deadline (d) presence using a narrow, reusable condition-checking workflow.

## When to Use
- Emails from executives (e) or with deadlines (d)
- When other conditions (a, b, c, f) are ambiguous or conflicting

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
1. **Check for executive sender (e)**: If true → **P1**
2. **Check for deadline (d)**: If true → **P1**
3. **Check for both e and d**: If true → **P0**
4. **Default**: If none of the above → **P3**

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate overrides of other conditions (a, b, c, f) when applicable

## Constraints / Guardrails
- Prioritizes e/d over other conditions in the evaluation order
- Assumes e/d are evaluated before other conditions in the priority logic
- Does not handle service failure (a), customer impact (b), workaround (c), or urgent request (f) as standalone triggers

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
