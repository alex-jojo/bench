---
name: HT-ht07-h16
description: |
  **Skill for Instance H16 with Default Hotel Reuse**
---

# Hotel Selection for Instance H16

## Purpose
Determine the correct hotel selection when condition **c** (three consecutive nights) is true and condition **d** (arrival after 22:00) is false, while reusing the default Qinglan Hotel selection logic.

## When to Use
This skill is used when:
- Condition **c** (three consecutive nights) is true.
- Condition **d** (arrival before 22:00) is false.
- No higher-priority conditions (a, b) are true.

## Inputs / Expected Context
- A business trip itinerary with three consecutive nights (condition **c** is true).
- Lead guest arrives before 22:00 on the check-in date (condition **d** is false).
- No higher-priority conditions (a, b) are met.
- Historical feedback confirms "Hechuan Hotel" is incorrect in this scenario.

## Workflow
1. Verify that condition **c** (three consecutive nights) is true.
2. Confirm condition **d** (arrival before 22:00) is false.
3. Check if any higher-priority conditions (a, b) are true. If so, use their corresponding hotel.
4. If no higher-priority conditions are true, **reuse the default Qinglan Hotel selection** as per [reuse skill: default-qinglan-hotel-selection | when: all six conditions (a-f) are false | provides: default hotel selection].

## Verification
- Ensure condition **c** is explicitly true and condition **d** is explicitly false.
- Confirm that no higher-priority conditions (a, b) are true.
- Validate that the selected hotel aligns with historical feedback ruling out "Hechuan Hotel" in this scenario.
- Cross-check with the default Qinglan Hotel selection logic when all six conditions (a-f) are false.

## Constraints / Guardrails
- This skill assumes the evaluation order (a → b → c → default) is followed.
- Only applicable when condition **c** is true and **d** is false.
- Does not override higher-priority conditions (a, b) if they are true.

## Output
The correct hotel selection, which avoids "Hechuan Hotel" and either selects the hotel associated with condition **c** or defaults to **Qinglan Hotel** if no higher conditions are met.
