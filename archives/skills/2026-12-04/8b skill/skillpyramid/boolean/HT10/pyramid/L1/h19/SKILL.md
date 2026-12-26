---
name: HT-ht10-h19
description: |
  Hotel selection for instance H19 with condition-a priority logic reuse
---

# HT-ht10-h19 Hotel Selection

## Purpose
Selects the appropriate hotel for instance H19 by evaluating conditions e, d, and f, with priority logic from condition-a rules.

## When to Use
When evaluating hotel options for a trip where conditions e (first visit), d (arrival after 22:00), and f (two travelers) are true, and conditions a, b, c are false.

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan
- Condition status: a=false, b=false, c=false

## Workflow
1. Confirm conditions a, b, c are false (meeting at 09:30, intercity leg is a flight, stay is two nights)
[reuse skill: condition-a-priority-rules | when: a is true | provides: priority rules and Hechuan exclusion]
2. Apply priority rules in order:
   - First priority: Yunbo Hotel (H09, H18)
   - Second priority: Qinglan Hotel (H04, H08)
   - Third priority: Songting Hotel (H02)
   - Fourth priority: Hechuan Hotel (H01) is excluded only when a is true
3. Evaluate conditions e (first visit) and d (arrival after 22:00) as primary selectors
4. Select hotel based on first true condition (e) or default logic

## Verification
- Confirm conditions a, b, c are false
- Validate priority rules follow Yunbo > Qinglan > Songting order
- Ensure Hechuan Hotel is excluded only when a is true
- Confirm hotel selection aligns with first true condition (e) or default

## Constraints / Guardrails
- Only applies when conditions a, b, c are false
- Priority rules must follow company policy
- Cannot resolve conflicts between conditions d and e

## Output
Selected hotel from: Yunbo (highest priority), Qinglan, Songting (Hechuan is excluded when a is true)
