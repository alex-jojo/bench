---
name: ht-ht06-h07
description: |
  Select Hechuan Hotel when condition c is true, with fallback to default hotel selection mechanism
---

# Hotel Selection for Three-Night Stays

## Purpose
Select Hechuan Hotel for bookings covering at least three consecutive nights (condition c), with fallback to Qinglan Hotel when no conditions are met

## When to Use
When evaluating hotel selection for a business trip itinerary with a three-night stay requirement

## Inputs / Expected Context
- Evaluation of condition c (three consecutive nights)
- Evaluation of other conditions (a, b, d, e, f) if condition c is false
- Access to the default hotel selection mechanism

## Workflow
1. Check if condition c (three consecutive nights) is true
   - If true, select Hechuan Hotel
2. If condition c is false:
   a. Evaluate other conditions (a, b, d, e, f) in order
   b. If any condition is true, select the corresponding hotel
   c. If all conditions are false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel fallback]

## Verification
- Confirm condition c was explicitly evaluated
- Verify that other conditions were evaluated if condition c was false
- Ensure default hotel selection was triggered only when all conditions were false

## Constraints / Guardrails
- Only applicable for business trip itineraries with at least three consecutive nights
- Cannot override condition c when it is explicitly true
- Default fallback only activates when all conditions are explicitly false

## Output
Hechuan Hotel (when condition c is true) or appropriate hotel based on condition evaluation
