---
name: HT-ht10-h15
description: |
  Selects a hotel based on default logic when no single condition is met.
---

# Hotel-Selector-with-Default-Fallback

## Purpose  
Select the contract hotel for a business trip, using a default option when no single condition (a-f) directly maps to a specific hotel.

## When to Use  
- When evaluating hotel selection for a business trip.  
- When all conditions (a-f) are false, and no individual condition (e.g., **a**, **b**, **c**, **d**, **e**, or **f**) maps to a specific hotel.  

## Inputs / Expected Context  
- The full set of conditions (a-f) for the trip itinerary.  
- The default hotel mapping (not explicitly defined in this skill).  

## Workflow  
1. Evaluate each of the six conditions (a-f) in sequence.  
2. For each condition, use the [reuse skill: single-condition-hotel-selector | when: condition is true | provides: hotel selection] to check if it directly maps to a specific hotel.  
3. If any condition is true, select the associated hotel and stop further evaluation.  
4. If all conditions are false, use the default hotel mapping (not Hechuan Hotel, as confirmed by feedback).  

## Verification  
- Confirm that all six conditions (a-f) are false.  
- Validate that the default hotel (not Hechuan Hotel) is selected as the output.  

## Constraints / Guardrails  
- This skill only applies when no individual condition (a-f) is true.  
- The default hotel mapping must be explicitly defined elsewhere (not in this skill).  

## Output  
- The default hotel (not Hechuan Hotel) when all conditions (a-f) are false.
