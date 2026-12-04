---
name: HT-ht08-h04
description: |
  **Provisional Skill for Instance H04** using shared atomic condition checks
---

# Provisional Skill for Instance H04
## Purpose
Determine the correct hotel label based on conditions involving first visit, train arrival, 3-night stay, and early meeting time checks using a shared atomic condition evaluation system.

## When to Use
When evaluating hotel selection for a business trip with specific conditions related to first visits, travel mode, stay duration, and meeting times.

## Inputs / Expected Context
- Lead guest's first visit status (e)
- Final intercity travel mode (b)
- Booking duration (c)
- Meeting start time after check-in (a)
- Destination city
- Hotel options and their associated condition mappings

## Workflow
1. [reuse skill: atomic-condition-check | when: evaluating condition a | provides: condition a status]
2. [reuse skill: atomic-condition-check | when: evaluating condition b | provides: condition b status]
3. [reuse skill: atomic-condition-check | when: evaluating condition c | provides: condition c status]
4. [reuse skill: atomic-condition-check | when: evaluating condition d | provides: condition d status]
5. [reuse skill: atomic-condition-check | when: evaluating condition e | provides: condition e status]
6. [reuse skill: atomic-condition-check | when: evaluating condition f | provides: condition f status]
7. Evaluate conditions in order (a → b → c → d → e → f). Apply corresponding hotel label rules for the first true condition.
8. If no conditions are true, use the default hotel label.
9. Confirm hotel label based on first true condition evaluation.

## Verification
- Validate each condition (a-f) using atomic-condition-check with appropriate inputs.
- Cross-reference condition results with hotel label mappings.
- Ensure evaluation order (a → b → c → d → e → f) is strictly followed.
- Confirm default hotel label is applied when all conditions are false.

## Constraints / Guardrails
- Requires accurate data for all six conditions (a-f) to be evaluated
- Assumes atomic-condition-check correctly implements all six atomic checks
- Maintains ambiguity in condition prioritization without explicit rules
- Does not validate hotel label mappings directly

## Output
Hotel label ("Songting Hotel", "Yunbo Hotel", etc.) based on first true condition evaluation using atomic checks
