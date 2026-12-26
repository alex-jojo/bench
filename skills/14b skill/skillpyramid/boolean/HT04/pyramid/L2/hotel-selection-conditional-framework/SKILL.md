---
name: hotel-selection-conditional-framework
description: |
  **Hotel Selection Based on Ordered Conditional Evaluation**
---

# Hotel Selection Based on Ordered Conditional Evaluation

## Purpose
Provide a generalized framework for selecting a contract hotel by evaluating three ordered conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply a default selection. Specific hotel mappings are defined in lower-level skills.

## When to Use
Use when evaluating business trip itineraries to select a hotel based on pre-defined logical conditions involving arrival time, travel method, stay duration, and visit status.

## Inputs / Expected Context
- Business trip itinerary with check-in date, arrival time, and meeting schedule
- Travel details (intercity transport type, group size)
- Stay duration and visit history for the destination

## Workflow
1. Evaluate condition **a**: Meeting starts strictly before 09:00 on the morning after check-in
2. If **a** is true, select the hotel mapped to this condition
3. If **a** is false, evaluate condition **b**: Final intercity leg is a train
4. If **b** is true, select the hotel mapped to this condition
5. If **b** is false, evaluate condition **c**: Booking covers at least three consecutive nights
6. If **c** is true, select the hotel mapped to this condition
7. If all conditions are false, apply the default hotel selection

## Verification
- Confirm the evaluation order of conditions (a → b → c)
- Validate that the first true condition determines the hotel selection
- Ensure default hotel is applied when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict sequence (a first, then b, then c)
- Default hotel is only applied when all three conditions are explicitly false
- Specific hotel mappings for each condition are defined in lower-level skills

## Output
A contract hotel selected based on the first true condition (a, b, or c) or the default selection when all conditions are false.
