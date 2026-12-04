---
name: HT-ht08-h15
description: |
  Select Songting Hotel if the first meeting after check-in starts before 09:00 (condition a).
---

# Hotel Selection for Early Meeting
## Purpose
Select **Songting Hotel** when the first meeting after check-in starts strictly before 09:00 (condition a is true).

## When to Use
When evaluating hotel selection for a business trip where the first meeting after check-in starts before 09:00.

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting start time on the morning after check-in
- Travel itinerary details (intercity leg mode, arrival time)
- Booking duration (number of nights)
- Destination city visit status (first visit)
- Group size (including lead guest)

## Workflow
1. [reuse skill: atomic-condition-check | when: condition a | provides: condition a check result]
   - Input: check-in date, meeting start time
2. If condition a is true, select **Songting Hotel**.
3. If condition a is false:
   a. [reuse skill: atomic-condition-check | when: condition c | provides: condition c check result]
      - Input: booking duration (nights)
   b. [reuse skill: atomic-condition-check | when: condition d | provides: condition d check result]
      - Input: arrival date/time
   c. If **c AND d** is true, select **Yunbo Hotel**.
4. If **c AND d** is false:
   a. [reuse skill: atomic-condition-check | when: condition e | provides: condition e check result]
      - Input: destination city visit status
   b. If condition e is true, select **Hechuan Hotel**.
   c. If condition e is false:
      i. [reuse skill: atomic-condition-check | when: condition b | provides: condition b check result]
         - Input: intercity travel mode, arrival details
      ii. [reuse skill: atomic-condition-check | when: condition f | provides: condition f check result]
          - Input: group size
      iii. If **b AND f** is true, select **Hechuan Hotel**.
5. If all conditions are false, use the default **Qinglan Hotel**.

## Verification
- Confirm condition a evaluation via atomic-condition-check with meeting time and check-in date.
- Validate fallback conditions (c, d, e, b, f) in sequence using atomic-condition-check with appropriate inputs.
- Ensure correct logical operators (AND/OR) are applied between conditions.

## Constraints / Guardrails
- Condition a takes precedence over all other conditions.
- Does not evaluate conditions beyond the first triggered rule.
- Requires explicit input data for each atomic condition check.

## Output
Hotel label: **Songting Hotel** (if a is true), or fallback options based on subsequent conditions.
