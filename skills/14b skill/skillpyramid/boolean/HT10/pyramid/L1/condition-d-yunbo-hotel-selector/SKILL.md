---
name: condition-d-yunbo-hotel-selector
description: |
  Delegates to the single-condition-hotel-selector to map condition **d** (arrival ≥22:00 on check-in date) to **Yunbo Hotel**.
---

# Condition-d-Yunbo-Hotel-Selector  

## Purpose  
Determine the contract hotel for trips where the lead guest arrives at or after 22:00 on the check-in date (condition **d**) by delegating to the single-condition-hotel-selector.  

## When to Use  
- When evaluating hotel selection for a business trip.  
- When condition **d** (arrival ≥22:00 on check-in date) is explicitly true.  

## Inputs / Expected Context  
- Lead guest’s local arrival date and time at the destination.  
- Check-in date (same as arrival date if arrival occurs on the check-in day).  
- The specific condition (d) and associated hotel (Yunbo Hotel) to evaluate.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: condition d is true | provides: hotel selection based on single condition]  
   - Pass condition **d** (arrival ≥22:00 on check-in date) and map it to **Yunbo Hotel**.  
   - This skill evaluates **d** and returns **Yunbo Hotel** if true, overriding other conditions.  

## Verification  
- Confirm arrival time meets **d** (≥22:00 on check-in date).  
- Validate that **Yunbo Hotel** is selected via the single-condition-hotel-selector.  

## Constraints / Guardrails  
- **d** must be evaluated first in the condition hierarchy (as per task rules).  
- This skill relies on the single-condition-hotel-selector to handle fallback logic when **d = false**.  

## Output  
- **Yunbo Hotel** when **d = true**, via the single-condition-hotel-selector.
