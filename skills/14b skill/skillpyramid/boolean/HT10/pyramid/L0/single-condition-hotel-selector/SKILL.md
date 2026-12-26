---
name: single-condition-hotel-selector
description: |
  Evaluates a single condition and maps it to a specific hotel, overriding other conditions when true.
---

# Single-Condition-Hotel-Selector

## Purpose  
Determine the contract hotel based on a single condition (e.g., **a**, **b**, **c**, **d**, **e**, or **f**) that directly maps to a specific hotel, overriding other conditions when true.

## When to Use  
- When evaluating hotel selection for a business trip.  
- When a specific condition (e.g., **a**, **b**, **c**, **d**, **e**, or **f**) is explicitly true and maps to a unique hotel.  

## Inputs / Expected Context  
- The specific condition (e.g., **a**, **b**, **c**, **d**, **e**, or **f**) to evaluate.  
- The hotel associated with the condition (e.g., Hechuan Hotel for **a**, Yunbo Hotel for **d**).  
- The full set of conditions (a-f) for fallback logic if the primary condition is false.  

## Workflow  
1. Identify the condition (e.g., **a**, **b**, **c**, **d**, **e**, or **f**) that directly maps to a specific hotel.  
2. Evaluate whether the condition is true based on the trip itinerary and task rules.  
3. If the condition is true, select the associated hotel and override other conditions.  
4. If the condition is false, defer to the next condition in the hierarchy or the default hotel selection.  

## Verification  
- Confirm the condition is true (e.g., **d** = arrival ≥22:00 on check-in date).  
- Validate that the associated hotel is selected as the output.  

## Constraints / Guardrails  
- The condition must be evaluated in the correct order per task rules (e.g., **d** takes precedence over **a**).  
- This skill does not handle scenarios where multiple conditions are true or the condition is false.  

## Output  
- The specific hotel (e.g., Yunbo Hotel, Hechuan Hotel, Qinglan Hotel, Songting Hotel) when the associated condition is true.

[reuse skill: single-condition-hotel-selector | when: condition evaluation | provides: hotel selection]
