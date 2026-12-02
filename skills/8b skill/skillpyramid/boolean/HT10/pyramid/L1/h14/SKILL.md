---
name: HT-ht10-h14
description: |
  Hotel selection for instance H14 using condition-a priority rules with reuse of shared logic
---

# Hotel Selection for Instance H14

## Purpose
Selects the appropriate hotel based on condition evaluation order, leveraging shared priority rules for hotel selection.

## When to Use
For trips where condition `a` (meeting before 09:00 on check-in day) is true, with 2 travelers and train arrival.

## Inputs / Expected Context
- Trip itinerary with check-in date and 08:59 meeting
- Lead guest's train arrival
- Hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. [reuse skill: condition-a-priority-rules | when: condition `a` is true | provides: prioritized hotel selection]
2. Confirm meeting time is strictly before 09:00 on check-in day
3. Validate train arrival (condition `b` true)
4. Ensure no conflicting conditions (d) override priority rules

## Verification
- Confirm 08:59 meeting time meets condition `a` criteria
- Validate hotel selection aligns with shared priority rules
- Ensure Hechuan Hotel exclusion for condition `a` scenarios

## Constraints / Guardrails
- Only applies when condition `a` is true
- Requires valid train arrival (condition `b` true)
- Cannot resolve conflicts between conditions `d` and `a`

## Output
Selected hotel from: Yunbo (highest priority), Qinglan, Songting (Hechuan is excluded)
