---
name: HT-ht12-h01
description: |
  Select Songting Hotel when condition `a` is true after priority evaluation using condition-priority-enforcement
---

# Hotel Selection for Condition `a`

## Purpose
Select **Songting Hotel** when condition `a` (meeting before 09:00 on check-in day after) is true after enforcing priority order

## When to Use
When evaluating trip itineraries where condition `a` is the first true condition in the a → b → c priority sequence

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Reuse of condition-priority-enforcement skill to determine condition priority

## Workflow
1. [reuse skill: condition-priority-enforcement | when: condition priority check | provides: ordered condition evaluation]
2. If condition `a` is the first true condition, select **Songting Hotel**
3. If `a` is false, allow subsequent conditions (`b`, `c`) to determine hotel selection via other skills

## Verification
Confirm **Songting Hotel** is selected only when condition `a` is true and prioritized over other conditions

## Constraints / Guardrails
- Only applies when `a` is the first true condition
- Relies on condition-priority-enforcement to enforce priority order
- Does not handle hotel selection for other conditions

## Output
**Songting Hotel** when condition `a` is true and prioritized
