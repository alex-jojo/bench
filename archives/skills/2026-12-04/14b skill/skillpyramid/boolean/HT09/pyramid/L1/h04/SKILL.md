---
name: HT-ht09-h04
description: |
  **Skill for Future Cases:**
---

# Evaluate Hotel for Late Arrival and First-Time Visitors

## Purpose
Delegate hotel selection to the shared condition evaluation mechanism when the lead guest arrives after 22:00 on check-in date (d = true) and is visiting the city for the first time (e = true).

## When to Use
When the trip involves a late arrival (d = true) and a first-time visit (e = true) to the destination city.

## Inputs / Expected Context
- Confirmed d = true (arrival at/after 22:00 on check-in date)
- Confirmed e = true (first visit to destination)
- All six conditions (a-f) evaluated for the trip
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Predefined condition evaluation order (a → b → c → d → e → f)

## Workflow
[reuse skill: evaluate-conditions-select-hotel | when: d=true and e=true | provides: hotel selection based on condition order]
1. Pass the evaluated conditions (a-f) to the shared evaluation skill
2. Allow the shared skill to determine the first applicable condition and corresponding hotel
3. Return the selected hotel from the shared evaluation process

## Verification
- Confirm d = true and e = true are passed to the shared skill
- Verify the shared skill evaluates conditions in correct order
- Ensure the returned hotel matches the first true condition's mapping

## Constraints / Guardrails
- Must explicitly pass d = true and e = true to the shared skill
- Cannot assume hotel mappings - rely on shared skill's condition-to-hotel definitions
- The default hotel is only used when all conditions are false

## Output
Hotel selected by the shared evaluation mechanism based on first true condition in sequence
