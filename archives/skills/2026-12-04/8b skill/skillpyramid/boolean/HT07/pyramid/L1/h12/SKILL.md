---
name: HT-ht07-h12
description: |
  Skill: Evaluates hotel selection conditions using the standardized condition-evaluation-process to determine the correct hotel based on trip itinerary data.
---

## Skill: Evaluates hotel selection conditions using the standardized condition-evaluation-process to determine the correct hotel based on trip itinerary data.

## Purpose
Selects the appropriate hotel by leveraging the standardized condition evaluation process to ensure consistent and prioritized decision-making.

## When to Use
When selecting a hotel based on trip itinerary data, including meeting times, travel modes, stay duration, and group size.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for train, false for flight/bus/car)
- Condition c: Booking covers at least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to the destination
- Condition f: At least two people on the trip
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation-process | when: conditions a, b, c, d, e, f are evaluated | provides: prioritized hotel selection logic]
1. Invoke the condition-evaluation-process to determine the selected hotel based on the first true condition or default.
2. Return the hotel name provided by the condition-evaluation-process.

## Verification
Confirm the selected hotel matches the first true condition's mapped option or defaults to Qinglan Hotel when all conditions are false.

## Constraints / Guardrails
- Relies on the condition-evaluation-process for strict condition ordering and prioritization.
- Default (Qinglan Hotel) only applies when all conditions are false.
- This skill does not redefine condition-to-hotel mappings; those are handled by the process skill.

## Output
Selected hotel name (Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel)
