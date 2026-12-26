---
name: HT-ht09-h06
description: |
  **Skill for Instance H06:**
---

# Hotel Selection Based on First True Condition

## Purpose
Determine the appropriate hotel for a business trip by delegating condition evaluation to a shared atomic skill and applying instance-specific rule mappings.

## When to Use
When selecting a hotel for a trip based on conditions related to meeting times, arrival details, travel mode, stay duration, and visit history.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to condition identifiers (a, e AND d, b, c, default)
- Local time zone of the destination

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: conditions a-f are available | provides: first true condition identifier]
2. Map the identified condition to its associated hotel selection rule:
   - If condition a is true → Select hotel associated with a
   - If condition e AND d is true → Select hotel associated with e AND d
   - If condition b is true → Select hotel associated with b
   - If condition c is true → Select hotel associated with c
   - If all false → Use default hotel
3. Return the selected hotel

## Verification
Confirm that:
- The shared skill evaluates conditions in the exact sequence [a, e AND d, b, c, default]
- The first true condition identifier is correctly received from the shared skill
- The hotel mapping aligns with the condition's associated rule

## Constraints / Guardrails
- Hotel mapping rules must be explicitly defined for each condition
- Evaluation order is guaranteed by the shared skill
- Requires complete condition set (a-f) to be available

## Output
The selected hotel based on the first true condition in the sequence [a, e AND d, b, c, default], determined via the shared evaluation skill
