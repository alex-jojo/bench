---
name: mx-mx10-h15
description: |
  Prioritizes emails based on deadline (d) or executive urgency (e + f) using shared condition-evaluation logic.
---

# Email Priority with Deadline or Executive Urgency

## Purpose
Determines priority (P0-P3) for emails containing deadlines or executive urgency by leveraging shared condition-evaluation logic for structured priority determination.

## When to Use
- When assessing urgency based on deadlines (d) or executive urgency (e + f)
- When prioritizing emails with time-sensitive requirements

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: email contains deadline or executive urgency | provides: structured priority determination]
1. Evaluate conditions using the shared condition-evaluation logic
2. Ensure alignment with organizational policy for deadline (d) and executive urgency (e + f) scenarios

## Verification
- Confirm priority aligns with shared condition evaluation logic
- Validate P1 assignment for deadline (d) and P2 for executive urgency (e + f) when earlier conditions are false

## Constraints / Guardrails
- Follows strict condition evaluation order from shared skill
- Maintains policy alignment for deadline (d) and executive urgency (e + f) scenarios
- Does not override service failure (a) or other priority conditions

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation
