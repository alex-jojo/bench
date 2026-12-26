---
name: HT-ht09-h06
description: |
  Select hotel based on first-visit and multi-person trip conditions
---

# Select Hotel for First-Time Multi-Person Trips

## Purpose
Delegate hotel selection to the shared condition-evaluation system while defining specific mappings for first-visit multi-person trips.

## When to Use
When the lead guest is visiting the destination for the first time (e) and the trip includes at least two people (f).

## Inputs / Expected Context
- Business trip itinerary with conditions a-f evaluated
- [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection logic]
- Explicit condition mapping: e AND f → Songting Hotel

## Workflow
1. Reuse the shared condition-evaluation system to check all six conditions in order (a → b → c → d → e → f)
2. When the first true condition is found:
   a. If the condition is e AND f, select Songting Hotel
   b. Otherwise, follow the default hotel selection from the shared system

## Verification
- Confirm the shared evaluation system was used
- Validate that e AND f was correctly mapped to Songting Hotel
- Ensure no other conditions override this mapping unless they appear earlier in the evaluation order

## Constraints / Guardrails
- Must follow the standard condition evaluation order (a-f)
- Only applies when e AND f are both true
- Hotel mapping must be explicitly defined in this skill

## Output
Songting Hotel when e AND f are true, otherwise result from shared system
