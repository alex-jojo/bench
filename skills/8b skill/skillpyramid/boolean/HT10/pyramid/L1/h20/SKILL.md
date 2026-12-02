---
name: HT-ht10-h20
description: |
  Selects Songting Hotel when lead guest's train arrival (b = true) is evaluated first, using condition-a priority rules
---

# HT-ht10-h20: Train Arrival Hotel Selection

## Purpose
Selects Songting Hotel when the lead guest arrives by train (b = true) and this condition is evaluated before others, using the condition-a priority framework.

## When to Use
When evaluating hotel options for a trip where the lead guest's intercity leg is a train (b = true) and this condition is checked before other conditions like a or d.

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan
- Condition-a priority rules (Yunbo > Qinglan > Songting > Hechuan)

## Workflow
1. Check if lead guest's intercity leg is a train (b = true)
2. [reuse skill: condition-a-priority-rules | when: b = true | provides: priority-based selection]
3. If b = true and evaluated first, return Songting Hotel as per priority rules
4. If other conditions (a/d) override, follow their priority logic

## Verification
- Confirm train arrival (b = true)
- Validate Songting Hotel is selected when b is true and evaluated first
- Ensure priority rules are applied consistently with condition-a-priority-rules

## Constraints / Guardrails
- Only applies when b = true
- Must check condition b before other conditions (a/d)
- Cannot override condition-a priority rules when a = true

## Output
Selected hotel: Songting Hotel (when b = true and evaluated first)
