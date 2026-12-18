---
name: mx-mx10-h03
description: |
  Determines email priority for cases where customer business is blocked or no workaround exists, delegating to shared condition evaluation logic.
---

# MX-mx10-h03 Priority Determination

## Purpose
Assigns priority P2 when customer business is blocked (b) or no workaround exists (c), using shared condition evaluation logic.

## When to Use
- When assessing emails with blocked customer business or no workaround
- When prioritizing tasks according to organizational policies

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
1. [reuse skill: condition-evaluation-for-priority-assignment | when: b OR c | provides: structured condition-checking]
2. If the result of condition evaluation is P2, assign **P2** as priority.
3. If all conditions are false, default to **P3**.

## Verification
- Confirm P2 is assigned when b or c is true and condition evaluation returns P2
- Validate default P3 when no conditions are met

## Constraints / Guardrails
- Delegates to shared condition-evaluation logic
- Maintains priority mapping for b/c conditions
- Preserves original priority logic for specific cases

## Output
- Priority level (P2 or P3) based on condition evaluation
