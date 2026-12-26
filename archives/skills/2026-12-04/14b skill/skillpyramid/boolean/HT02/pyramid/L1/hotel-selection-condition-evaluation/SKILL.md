---
name: hotel-selection-condition-evaluation
description: |
  Evaluate ordered conditions (a-f) sequentially to select a contract hotel, with the first true condition determining the choice and a default fallback if all conditions are false.
---

# Hotel Selection Condition Evaluation  

## Purpose  
Define the overarching logic for selecting a contract hotel by evaluating six ordered conditions (a-f) in sequence, with the first true condition dictating the selection and a default hotel chosen if no conditions apply.  

## When to Use  
When determining the correct contract hotel for a business trip based on structured conditions (a-f) and their prioritization.  

## Inputs / Expected Context  
- The six conditions (a-f) with their truth values for the trip.  
- A list of four available hotels (Songting, Yunbo, Hechuan, Qinglan).  
- A defined default hotel selection rule.  

## Workflow  
1. Evaluate condition **a** (early morning meeting) first. If true, select the hotel mapped to **a**.  
2. If **a** is false, evaluate **b** (train as final leg). If true, select the hotel mapped to **b**.  
3. Continue sequentially through conditions **c**, **d**, **e**, and **f**.  
4. If none of the conditions are true, apply the predefined default hotel selection.  

## Verification  
Confirm that the selected hotel matches the first true condition's mapping or the default rule, ensuring no higher-priority condition was overlooked.  

## Constraints / Guardrails  
- The order of conditions (a-f) is strictly enforced.  
- Lower-level skills define specific condition-to-hotel mappings, which this skill does not override.  
- The default hotel must be explicitly defined in the task rules.  

## Output  
A selected contract hotel based on the first true condition or the default rule.
