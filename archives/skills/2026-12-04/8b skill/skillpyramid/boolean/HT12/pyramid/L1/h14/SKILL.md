---
name: HT-ht12-h14
description: |
  Hotel selection when first visit (e), three-night stay (c), and arrival after 22:00 (d) are true
---

# Hotel Selection for First Visit with Extended Stay

## Purpose
Select a hotel when the lead guest is visiting the city for the first time (e), the stay spans three consecutive nights (c), and arrival occurs at or after 22:00 on the check-in date (d)

## When to Use
When conditions e, c, and d are all true, and "Qinglan Hotel" has been ruled out

## Inputs / Expected Context
- Condition e (first visit)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition evaluation priority from [reuse skill: condition-priority-enforcement | when: selecting hotel based on conditions a, b, c | provides: ordered condition-checking]

## Workflow
1. [reuse skill: condition-priority-enforcement | when: selecting hotel based on conditions a, b, c | provides: ordered condition-checking]
2. If condition a (meeting before 09:00) is true, use associated hotel
3. If a is false but condition b (train intercity leg) is true, use associated hotel
4. If b is false but condition c (three consecutive nights) is true, select hotel based on remaining criteria
5. If all three are false, use default hotel selection (excluding Qinglan Hotel)

## Verification
Confirm hotel selection excludes Qinglan Hotel and follows the a → b → c condition priority

## Constraints / Guardrails
- Must exclude Qinglan Hotel when e, c, and d are true
- Follows strict a → b → c condition priority from shared skill
- Does not include hotel-specific mappings beyond exclusion criteria

## Output
Hotel selection from Songting Hotel, Yunbo Hotel, or Hechuan Hotel
