---
name: HT-ht08-h01
description: |
  Select hotel based on condition priority using the shared hotel selection skill.
---

# Hotel Selection for HT-ht08-h01

## Purpose
Delegate hotel selection to a shared condition-priority skill for consistent evaluation.

## When to Use
- When determining the correct hotel based on trip conditions
- When the lead guest arrives by train (condition b) or meets specific arrival/time criteria

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
[reuse skill: hotel-selection-condition-priority | when: evaluating hotel selection | provides: condition-priority hotel selection]
- The shared skill evaluates conditions in order (a → b → c → d)
- If condition b (train arrival) is true, selects Yunbo Hotel
- If condition a (meeting before 09:00) is true, selects Hechuan Hotel
- If condition c (three nights) is true, selects Songting Hotel
- If condition d (arrival after 22:00) is true, selects Qinglan Hotel
- Default is Qinglan Hotel if none apply

## Verification
- Confirm the shared skill's condition evaluation order
- Validate hotel selection matches the first true condition
- Ensure the default is used when all conditions are false

## Constraints / Guardrails
- Prioritizes condition b (train arrival) over other conditions
- Maintains compatibility with all six conditions (a-f)
- Ensures consistent hotel selection logic across skills

## Output
Hotel selection based on first true condition (a, b, c, d) or default (Qinglan Hotel)
