---
name: ht-ht09-h10
description: |
  Determines hotel selection when condition a is true, excluding Songting Hotel
---

# Hotel Selection for Condition a

## Purpose
Identifies the correct hotel when condition a is satisfied, ensuring Songting Hotel is excluded based on feedback.

## When to Use
- Condition a (meeting before 09:00 on the day after check-in) is true
- Hotel selection requires excluding Songting Hotel for this condition

## Inputs / Expected Context
- Condition a status (meeting time)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option
- Feedback confirming Songting Hotel is invalid for condition a

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions a/b/c are evaluated | provides: prioritized condition outcome]
2. If condition a is true: 
   - Exclude Songting Hotel from possible options
   - Apply remaining condition-to-hotel mappings or default logic as determined by condition-evaluation-order

## Verification
- Confirm Songting Hotel is excluded when condition a is true
- Validate condition evaluation order (a → b → c) via condition-evaluation-order
- Ensure no conflicts with other condition mappings

## Constraints / Guardrails
- Must be used with condition-evaluation-order for proper prioritization
- Feedback about Songting Hotel invalidity must be explicitly included
- Cannot override condition evaluation sequence from condition-evaluation-order

## Output
- Selected hotel from Yunbo, Hechuan, or Qinglan when condition a is true
