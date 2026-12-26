---
name: HT-ht06-h20
description: |
  **Provisional Skill for Instance H20** with default fallback reference
---

# Provisional Skill for Instance H20

## Purpose
Select Qinglan Hotel if condition **a** (early morning meeting) is true, or use fallback when all conditions are false

## When to Use
When evaluating hotel selection for a business trip itinerary with specific meeting time constraints

## Inputs / Expected Context
- Evaluation of conditions **a**, **d**, and **b** (early meeting, late arrival, train travel)
- Determination that none of the conditions are true

## Workflow
1. Check if condition **a** (meeting starts before 09:00 on morning after check-in) is true. If yes, select Qinglan Hotel.
2. If **a** is false, evaluate condition **d** (arrival at or after 22:00 on check-in date). If true, select corresponding hotel.
3. If **d** is false, evaluate condition **b** (train travel as intercity leg). If true, select corresponding hotel.
4. If none of **a**, **d**, or **b** are true, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: fallback hotel selection]

## Verification
- Confirm condition **a** was explicitly evaluated and found false
- Confirm conditions **d** and **b** were evaluated and found false
- Verify reuse reference to default hotel selection skill was triggered

## Constraints / Guardrails
- Only applies to business trip itineraries with local check-in times
- Cannot override condition **a** if explicitly true
- Default fallback only used when all three conditions are false

## Output
Qinglan Hotel (either directly via condition **a** or via fallback reuse reference)
