---
name: HT-ht08-h13
description: |
  Select Hechuan Hotel if three consecutive nights (c) and late arrival (d) are both true.
---

# Check Three-Night Stay and Late Arrival for Hechuan Hotel
## Purpose
Select **Hechuan Hotel** if the booking includes **three consecutive nights** (c) **and** the **hotel arrival is at or after 22:00** on the check-in date (d).

## When to Use
When evaluating the hotel selection process for **Hechuan Hotel** based on **c AND d**.

## Inputs / Expected Context
- Scheduled check-in date and time
- Hotel arrival date and time
- Check-in and check-out dates
- Booking confirmation details
- Condition identifiers (c, d)

## Workflow
1. [reuse skill: atomic-condition-check | when: checking condition c | provides: whether three consecutive nights are booked]
   - Input: condition identifier 'c' and booking details
2. [reuse skill: atomic-condition-check | when: checking condition d | provides: whether arrival is at or after 22:00]
   - Input: condition identifier 'd' and arrival time
3. If both checks return true, select **Hechuan Hotel**.
4. If either check returns false, proceed to evaluate subsequent conditions (e.g., **b** or **e**) in order.
5. If all conditions fail, default to **Songting Hotel**.

## Verification
- Confirm that **c AND d** are evaluated via atomic-condition-check with correct parameters.
- Ensure fallback to other conditions and default behavior is implemented.

## Constraints / Guardrails
- Does not consider other conditions (a, b, e, f) unless **c AND d** are false.
- Assumes accurate booking and arrival data.
- Relies on atomic-condition-check to validate individual conditions.

## Output
Selection of **Hechuan Hotel** if **c AND d** are true; otherwise, evaluation of subsequent conditions or default selection.
