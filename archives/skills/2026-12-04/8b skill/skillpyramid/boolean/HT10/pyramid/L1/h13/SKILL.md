---
name: HT-ht10-h13
description: |
  Selects hotel when d, e, and f conditions apply using priority rules and exclusion logic
---

# Hotel Selection for Late Arrival and First-Time Visit

## Purpose
Determines hotel selection when arrival is after 22:00 (d = true), it's a first visit (e = true), and the trip is solo (f = false). Uses priority rules from condition-a logic while excluding Hechuan Hotel under specific conditions.

## When to Use
When evaluating hotel options for a trip where d = true (arrival after 22:00), e = true (first-time visit), and f = false (single occupancy). 

## Inputs / Expected Context
- Trip itinerary with check-in date and arrival time
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. Confirm d = true (arrival after 22:00), e = true (first-time visit), and f = false (single occupancy)
2. [reuse skill: condition-a-priority-rules | when: a = true | provides: priority rules]
3. Apply priority rules in order:
   - First priority: Yunbo Hotel (H09, H18)
   - Second priority: Qinglan Hotel (H04, H08)
   - Third priority: Songting Hotel (H02)
   - Fourth priority: Hechuan Hotel (H01) is explicitly excluded when a = true or f = false
4. Return selected hotel from the prioritized list

## Verification
- Confirm arrival time is after 22:00 on check-in date
- Validate hotel selection follows priority order (Yunbo > Qinglan > Songting)
- Ensure Hechuan Hotel is excluded when a = true or f = false

## Constraints / Guardrails
- Only applies when d = true, e = true, and f = false
- Priority rules must align with company policy
- Cannot resolve conflicts between conditions d, e, and a

## Output
Selected hotel from: Yunbo (highest priority), Qinglan, Songting (Hechuan is excluded under specified conditions)
