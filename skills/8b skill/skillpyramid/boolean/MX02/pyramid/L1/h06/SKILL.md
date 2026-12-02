---
name: mx-mx02-h06
description: |
  Determines priority based on service failure, customer impact, no workaround, and urgent action conditions, delegating executive/deadline evaluation to a shared skill.
---

# Priority Determinant (Service Failure, Customer Impact, No Workaround, Urgent Action)

## Purpose
Evaluates email priority based on service failure (a), customer impact (b), no workaround (c), and urgent action (f). Uses a shared priority determinant for executive (e) and deadline (d) conditions.

## When to Use
- Emails with service failure (a), customer impact (b), no workaround (c), or urgent action (f)
- When executive sender (e) or deadline (d) are present and need prioritization

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Service failure (a), customer impact (b), no workaround (c), urgent action (f) as needed

## Workflow
1. [reuse skill: priority-determinant-e-d | when: e or d | provides: executive/deadline priority]
2. If service failure (a) AND customer impact (b) → **P0**
3. If no workaround (c) → **P2**
4. Default → **P3**

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate overrides of other conditions (a, b, c, f) when applicable

## Constraints / Guardrails
- Prioritizes executive sender (e) and deadline (d) over other conditions in the evaluation order
- Assumes e/d are evaluated before other conditions in the priority logic
- Does not handle service failure (a) or customer impact (b) as standalone triggers

## Output
- Priority level (P0, P1, P2, or P3) based on service failure, customer impact, no workaround, urgent action, and executive/deadline status
