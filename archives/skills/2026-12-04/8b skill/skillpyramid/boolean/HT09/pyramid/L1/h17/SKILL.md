---
name: ht-ht09-h17
description: |
  Selects Yunbo Hotel when condition a (meeting before 09:00 post-check-in) is true
---

# Hotel Selection for Condition a

## Purpose
Selects **Yunbo Hotel** when condition **a** (a meeting starts strictly before 09:00 on the day after check-in) is true, following standardized condition evaluation order.

## When to Use
- Condition **a** is evaluated as true
- Hotel selection requires prioritizing meeting time constraints

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions a/b/c are evaluated | provides: condition priority]
2. If condition **a** is true, select **Yunbo Hotel**
3. If condition **a** is false, defer to broader condition evaluation logic

## Verification
- Confirm condition **a** evaluation triggers **Yunbo Hotel** selection
- Validate fallback to shared condition evaluation when **a** is false

## Constraints / Guardrails
- Only applies when condition **a** is explicitly true
- Must be used with full condition evaluation process for other cases

## Output
- **Yunbo Hotel** when condition **a** is true
- Falls back to shared condition evaluation for other cases
