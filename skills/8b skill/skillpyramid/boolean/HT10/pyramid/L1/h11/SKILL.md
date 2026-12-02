---
name: HT-ht10-h11
description: |
  Selects hotel based on condition c (three consecutive nights) and integrates condition-a priority rules
---

# Hotel Selection for Three-Night Stay

## Purpose
Selects the appropriate hotel when the booking covers at least three consecutive nights, with integration of condition-a priority rules when applicable.

## When to Use
When evaluating hotel options for a trip where condition c ("The booking covers at least three consecutive nights") is true, or when condition a ("meeting before 09:00") is also true.

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan
- Condition status for `a` (meeting before 09:00) and `c` (three consecutive nights)

## Workflow
1. Check if condition `a` is true (meeting strictly before 09:00 on check-in day)
   - [reuse skill: condition-a-priority-rules | when: condition a is true | provides: priority rules]
   - If true, apply priority rules (Yunbo > Qinglan > Songting) and exclude Hechuan Hotel
2. If condition `a` is false, check if condition `c` is true (three consecutive nights)
   - If true, select **Qinglan Hotel**
   - If false, default to other condition-specific rules

## Verification
- Confirm condition `a` status and apply priority rules if true
- Validate condition `c` status and select Qinglan Hotel when true
- Ensure Hechuan Hotel is excluded when `a` is true

## Constraints / Guardrails
- Only applies when condition `c` is true or condition `a` is true
- Priority rules from condition-a-priority-rules must be explicitly applied when `a` is true
- Cannot resolve conflicts between conditions `a`, `c`, and `d`

## Output
Selected hotel based on condition-a priority rules (if `a` is true) or Qinglan Hotel (if `c` is true and `a` is false)
