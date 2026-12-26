---
name: TrainArrivalHotelSelection
description: |
  Selects the appropriate hotel for a train arrival based on arrival time and other conditions.
---

# Train Arrival Hotel Selection

## Purpose
Selects the correct hotel for a train arrival based on arrival time and other conditions.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true).
- When the arrival time is after 22:00 (condition d is true).
- When the arrival time is before 22:00 (condition d is false).

## Inputs / Expected Context
- Lead guest's final intercity leg (train).
- Arrival time relative to 22:00 on the check-in date.
- Other conditions (a, c, e, f) as per the evaluation order.

## Workflow
1. Check if the lead guest's final intercity leg is a train (condition b is true).
2. If true, evaluate the arrival time:
   - If arrival is after 22:00 (condition d is true), select Qinglan Hotel.
   - If arrival is before 22:00 (condition d is false), select Yunbo Hotel.
3. If condition b is false, evaluate other conditions (a, c, d, e, f) in order, using the first true condition.

## Verification
- Confirm that the selected hotel aligns with the first true condition (b) and the specific rule for train arrivals.
- Verify that the hotel selection adheres to the arrival time constraints (d).

## Constraints / Guardrails
- Prioritize condition b (train arrival) over other conditions.
- Ensure the selected hotel is within budget and available.
- Handle cases where multiple conditions are true by following the evaluation order.

## Output
- "Yunbo Hotel" if the lead guest arrives by train and before 22:00.
- "Qinglan Hotel" if the lead guest arrives by train and after 22:00.
- Default hotel selection based on the first true condition if train arrival is not applicable.
