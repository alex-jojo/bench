---
name: HT-ht10-h15
description: |
  Excludes Hechuan Hotel when condition c (three consecutive nights) is true by reusing condition-a-priority-rules exclusion logic
---

# HT-ht10-h15: Condition C Hotel Exclusion

## Purpose
Excludes Hechuan Hotel when condition c (three consecutive nights) is true by reusing the condition-a-priority-rules exclusion logic.

## When to Use
When evaluating hotel options for a trip where condition c (three consecutive nights) is true.

## Inputs / Expected Context
- Trip itinerary with check-in date and stay duration
- Hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. Confirm condition c is true (three consecutive nights)
2. [reuse skill: condition-a-priority-rules | when: condition c is true | provides: exclusion of Hechuan Hotel]
3. Return selected hotel from the prioritized list (excluding Hechuan Hotel)

## Verification
- Confirm condition c is true (three consecutive nights)
- Validate Hechuan Hotel is excluded
- Ensure hotel selection follows priority order (Yunbo > Qinglan > Songting)

## Constraints / Guardrails
- Only applies when condition c is true
- Relies on condition-a-priority-rules exclusion logic for Hechuan Hotel
- Cannot resolve conflicts between conditions `d` and `c`

## Output
Selected hotel from: Yunbo (highest priority), Qinglan, Songting (Hechuan is excluded)
