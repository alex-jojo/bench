---
name: HT-ht09-h05
description: |
  Selects Songting Hotel when conditions d (arrival time after 22:00) and f (group size ≥ 2) are true, using a shared condition evaluation mechanism.
---

# Hotel Selection Based on Conditions

## Purpose
Selects Songting Hotel when conditions d (arrival time after 22:00) and f (group size ≥ 2) are true, using a shared condition evaluation mechanism.

## When to Use
When evaluating hotel selection for a trip with at least two people (f = true) and arrival time after 22:00 (d = true).

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mapping rules for each condition
- Lead guest's travel details and booking information

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a, b, c are evaluated | provides: sequential condition checking]
2. If the shared logic identifies any of a, b, or c as true, select the corresponding hotel mapping.
3. If all conditions a, b, and c are false:
   a. Check if d = true (arrival ≥ 22:00) and f = true (group size ≥ 2).
   b. If both are true, select Songting Hotel.
   c. If not, apply the default hotel selection logic from the shared skill.

## Verification
Confirm the selected hotel matches the first true condition's mapping or the default logic, particularly validating that Songting Hotel is chosen when d = true and f = true.

## Constraints / Guardrails
- Conditions a, b, c must be evaluated in the strict order: a → b → c.
- Default logic is only used when all three conditions are false.
- Must be paired with condition-specific hotel mappings for accurate results.

## Output
The hotel selected based on the first true condition or default logic, with Songting Hotel as the fallback for d = true and f = true.
