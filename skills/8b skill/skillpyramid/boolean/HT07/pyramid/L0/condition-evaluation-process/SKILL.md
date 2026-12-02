---
name: condition-evaluation-process
description: |
  Reusable logic for evaluating conditions in strict order (a > b > c > d > e > f) to select a hotel based on the first true condition or default.
---

# Condition Evaluation Process

## Purpose
Determines the correct hotel by evaluating conditions in a strict priority order. Selects the hotel mapped to the first true condition or defaults to Qinglan Hotel if all conditions are false.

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
1. Evaluate condition a: If true, select hotel mapped to a.
2. If a is false, evaluate condition b: If true, select hotel mapped to b.
3. If b is false, evaluate condition c: If true, select hotel mapped to c.
4. If c is false, evaluate condition d: If true, select hotel mapped to d.
5. If d is false, evaluate condition e: If true, select hotel mapped to e.
6. If e is false, evaluate condition f: If true, select hotel mapped to f.
7. If all conditions are false, default to Qinglan Hotel.

## Verification
Confirm the selected hotel matches the first true condition's mapped option or defaults to Qinglan Hotel when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > b > c > d > e > f).
- Default (Qinglan Hotel) only applies when all conditions are false.
- This process does not define condition-to-hotel mappings; those are handled by specific hotel selection skills.

## Output
Selected hotel name (Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel)
