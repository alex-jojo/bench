---
name: ht-ht05-h03
description: |
  Determines the correct hotel when conditions a and c are true by leveraging the shared condition-evaluation-process.
---

# Hotel Selection for Conditions a and c

## Purpose
Identify the correct hotel when conditions `a` (meeting before 09:00 on check-in day) and `c` (three consecutive nights) are true by reusing the shared condition-evaluation-process.

## When to Use
When evaluating hotel options for a trip where both `a` and `c` are true, and the shared condition-evaluation-process should be triggered.

## Inputs / Expected Context
- Conditions `a` and `c` must be true.
- A list of available hotels: Songting, Yunbo, Hechuan, Qinglan.

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: sequential condition check]
2. The shared process automatically excludes Qinglan Hotel when both `a` and `c` are true, as defined in its condition-to-hotel mappings.

## Verification
Confirm that the shared condition-evaluation-process correctly excludes Qinglan Hotel when both `a` and `c` are true. Validate the selection aligns with the process's logic.

## Constraints / Guardrails
- Only applicable when `a` and `c` are true.
- Relies entirely on the shared condition-evaluation-process for condition resolution.

## Output
Selected hotel from Songting, Yunbo, or Hechuan when `a` and `c` are true, with Qinglan Hotel excluded via the shared process.
