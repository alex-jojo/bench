---
name: condition-d-to-yunbo-hotel-mapping
description: |
  Maps condition d (arrival after 22:00 on check-in date) to Yunbo Hotel selection.
---

# Condition D to Yunbo Hotel Mapping

## Purpose
Define the specific rule for selecting Yunbo Hotel when the lead guest arrives after 22:00 on the check-in date (d = true).

## When to Use
When evaluating condition d in the ordered sequence of condition checks for hotel selection.

## Inputs / Expected Context
- Trip itinerary details including arrival time on the check-in date
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel

## Workflow
1. [reuse skill: condition-evaluation-logic | when: evaluating condition d | provides: structured condition check]
2. If the arrival time is at or after 22:00 on the check-in date (d = true), select Yunbo Hotel.

## Verification
Confirm that the arrival time meets d = true criteria and the selected hotel is Yunbo Hotel.

## Constraints / Guardrails
- This rule only applies when condition d is evaluated in the ordered sequence
- Only activates if all prior conditions (a-c) are explicitly false
- Overrides subsequent conditions (e-f) if true

## Output
Yunbo Hotel when condition d is true, or no selection if condition d is false.
