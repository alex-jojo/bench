---
name: HT-ht07-h09
description: |
  Hotel selection for instance H09 using standardized condition evaluation
---

# HT-ht07-h09 Hotel Selection

## Purpose
Selects the correct hotel for instance H09 by evaluating conditions through a standardized process.

## When to Use
When selecting a hotel based on trip itinerary data, including meeting times, travel modes, stay duration, and group size.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (high-speed train)
- Condition c: Booking covers at least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to the destination
- Condition f: At least two people on the trip
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation-process | when: condition evaluation required | provides: ordered condition evaluation]
2. The shared process evaluates conditions in order (a > b > c > d > e > f) and selects the corresponding hotel
3. If all conditions are false, the shared process defaults to Qinglan Hotel

## Verification
Confirm the selected hotel matches the first true condition's mapped option or defaults to Qinglan Hotel when all conditions are false.

## Constraints / Guardrails
- Relies on the shared process to handle condition evaluation order and default handling
- Does not redefine condition-to-hotel mappings
- Assumes proper input context for all conditions

## Output
Selected hotel name (Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel)
