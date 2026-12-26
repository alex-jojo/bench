---
name: HT-ht10-h03
description: |
  Rules out Hechuan Hotel when train arrival (b) and late arrival (d) conditions are met
---

# HT-ht10-h03: Hechuan Exclusion for Train + Late Arrival

## Purpose
Excludes Hechuan Hotel when both train arrival (condition b) and late arrival (condition d) are true, leveraging priority rules from condition-a logic.

## When to Use
When evaluating hotel options for a trip where **condition b (train arrival)** and **condition d (arrival after 22:00)** are both true.

## Inputs / Expected Context
- Trip itinerary with check-in date and arrival time
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan
- Condition-a priority rules (Yunbo > Qinglan > Songting)

## Workflow
1. Confirm **condition b (train arrival)** and **condition d (arrival after 22:00)** are both true
2. [reuse skill: condition-a-priority-rules | when: conditions b and d are true | provides: priority-based hotel selection]
3. Apply priority rules from condition-a logic to select between Yunbo, Qinglan, and Songting
4. Explicitly exclude Hechuan Hotel when conditions b and d are true

## Verification
- Confirm train arrival (b) and late arrival (d) conditions are met
- Validate Hechuan Hotel is excluded
- Ensure selection follows condition-a priority order (Yunbo > Qinglan > Songting)

## Constraints / Guardrails
- Only applies when both b and d conditions are true
- Requires condition-a priority rules to be defined
- Cannot resolve conflicts between conditions b/d and other conditions (e.g., c, e)

## Output
Selected hotel from: Yunbo (highest priority), Qinglan, Songting (Hechuan is excluded)
