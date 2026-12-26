---
name: condition-to-hotel-mapper
description: |
  Maps trip conditions to hotels based on priority order and specific criteria
---

# Condition to Hotel Mapper

## Purpose
Selects the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic.

## When to Use
- When evaluating business trip itineraries with specific conditions (a, b, c, d, e, f)
- When determining hotel selection based on meeting times, arrival methods, stay duration, and group size

## Inputs / Expected Context
- Trip itinerary details including:
  - Meeting start time relative to check-in date
  - Lead guest's intercity arrival method (train, flight, coach)
  - Number of consecutive nights booked
  - Arrival time relative to 22:00 cutoff
  - First visit status
  - Group size

## Workflow
1. Evaluate conditions in priority order: a → b → c
2. If condition a is true (meeting before 09:00 on check-in day after), select **Hechuan Hotel**
3. If condition b is true (train arrival), select **Hechuan Hotel**
4. If condition c is true (three consecutive nights), select **Hechuan Hotel**
5. If all conditions a, b, c are false:
   - Check arrival time (d): if ≥22:00, select **Songting Hotel**
   - If first visit (e) is true, select **Hechuan Hotel**
   - If group size ≥2 (f), select **Yunbo Hotel**
   - Default: select **Qinglan Hotel**

## Verification
- Confirm the first true condition in the evaluation order
- Validate hotel selection against known correct mappings from historical data
- Ensure default logic handles all condition combinations

## Constraints / Guardrails
- Conditions are evaluated in strict priority order (a → b → c)
- Arrival time (d) only influences default logic
- Group size (f) only influences default logic
- First visit (e) only influences default logic

## Output
- Selected hotel from {Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel}
