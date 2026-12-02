---
name: ht-ht11-h16
description: |
  Selects Yunbo Hotel when conditions b = true and d = true using shared condition evaluation logic
---

# HT-ht11-h16: Yunbo Hotel Selection

## Purpose
Selects Yunbo Hotel when the lead guest arrives via train (b = true) and arrival time is after 22:00 (d = true) using shared condition evaluation logic.

## When to Use
- When the lead guest's intercity transport is a train (b = true)
- When arrival time is after 22:00 on the check-in date (d = true)

## Inputs / Expected Context
- Trip itinerary details including intercity transport type (b) and arrival time (d)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
[reuse skill: condition-evaluation-logic | when: b = true and d = true | provides: prioritized hotel selection]
1. Evaluate conditions a > b > c > d > e > f in order
2. If no conditions are met, use default hotel selection

## Verification
- Confirm b = true (train arrival) and d = true (arrival after 22:00)
- Validate hotel selection matches Yunbo Hotel

## Constraints / Guardrails
- Only applicable when b = true and d = true
- Must use shared condition evaluation logic for consistency

## Output
Yunbo Hotel when conditions b = true and d = true are met
