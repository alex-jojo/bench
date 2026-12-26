---
name: HT-ht10-h17
description: |
  Selects Yunbo Hotel when train arrival (b = true) and 3-night booking (c = true), using priority rules from condition-a logic
---

# HT-ht10-h17: Train Arrival with 3-Night Stay Hotel Selector

## Purpose
Selects Yunbo Hotel when a trip arrives by train (b = true) and includes a 3-night stay (c = true), leveraging priority rules from condition-a logic while excluding Hechuan Hotel.

## When to Use
When evaluating hotel options for a trip where:
- The lead guest arrives by a conventional passenger train (b = true)
- The booking covers at least three consecutive nights (c = true)

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan
- Condition-a priority rules (Yunbo > Qinglan > Songting, Hechuan excluded when a = true)

## Workflow
1. [reuse skill: condition-a-priority-rules | when: a = true | provides: priority order and Hechuan exclusion]
2. Confirm condition b (train arrival) is true
3. Confirm condition c (3 consecutive nights) is true
4. Apply priority rules: Yunbo Hotel (highest priority) > Qinglan Hotel > Songting Hotel
5. Exclude Hechuan Hotel when condition a is true
6. Return selected hotel from the prioritized list

## Verification
- Confirm train arrival (b = true) and 3-night stay (c = true)
- Validate hotel selection follows priority order (Yunbo > Qinglan > Songting)
- Ensure Hechuan Hotel is excluded when condition a is true

## Constraints / Guardrails
- Only applies when conditions b and c are true
- Priority rules must align with condition-a logic
- Cannot resolve conflicts between conditions d and a

## Output
Selected hotel: Yunbo Hotel (highest priority), Qinglan Hotel, or Songting Hotel (Hechuan Hotel excluded when a = true)
