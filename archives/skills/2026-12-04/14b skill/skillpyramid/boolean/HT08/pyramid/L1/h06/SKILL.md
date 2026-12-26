---
name: HT-ht08-h06
description: |
  Select **Songting Hotel** if conditions **c (three-night stay)** and **f (group size ≥2)** are both true, using shared atomic condition checks.
---

# Select Songting Hotel Based on Three-Night Stay and Group Size
## Purpose
Select Songting Hotel when conditions **c (three-night stay)** and **f (group size ≥2)** are both true, leveraging shared atomic condition checks.

## When to Use
When evaluating the first condition in the hotel selection process for Songting Hotel.

## Inputs / Expected Context
- Check-in and check-out dates
- Total number of travelers (including the lead guest)

## Workflow
1. [reuse skill: atomic-condition-check | when: check three-night stay | provides: condition c check]
   - Input: condition = "c", task data = check-in/check-out dates
2. [reuse skill: atomic-condition-check | when: verify group size ≥2 | provides: condition f check]
   - Input: condition = "f", task data = traveler count
3. If both checks return true, select **Songting Hotel**.
4. If either check returns false, proceed to evaluate subsequent conditions or defaults.

## Verification
- Confirm condition c (three-night stay) via atomic-condition-check with check-in dates.
- Confirm condition f (group size ≥2) via atomic-condition-check with traveler count.
- Ensure Songting Hotel is selected only when both conditions are met.

## Constraints / Guardrails
- Does not consider other conditions (a, b, d, e) unless subsequent rules override.
- Assumes accurate booking data and traveler count.

## Output
**Songting Hotel** if conditions **c AND f** are true; otherwise, defer to later conditions or defaults.
