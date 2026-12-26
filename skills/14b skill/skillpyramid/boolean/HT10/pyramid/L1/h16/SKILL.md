---
name: HT-ht10-h16
description: |
  **Provisional Skill for Instance H16** with reuse of single-condition-hotel-selector for condition a.
---

# Provisional Skill for Instance H16

## Purpose  
Determine the contract hotel for instance H16 by evaluating condition a (meeting starts strictly before 09:00 on the morning after check-in) using the single-condition-hotel-selector, which maps condition a to Hechuan Hotel.

## When to Use  
- When evaluating hotel selection for instance H16.  
- When condition a (meeting before 09:00) is explicitly true and must override other conditions.  

## Inputs / Expected Context  
- The specific condition **a** (meeting starts strictly before 09:00 on the morning after check-in).  
- The hotel associated with condition a (Hechuan Hotel).  
- The full set of conditions (a-f) for fallback logic if the primary condition is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: condition a is true | provides: hotel selection based on condition a]  
2. If condition a is true, select Hechuan Hotel as the contract hotel.  
3. If condition a is false, defer to the next condition in the hierarchy or the default hotel selection.  

## Verification  
- Confirm condition a is true (meeting starts before 09:00 on the morning after check-in).  
- Validate that Hechuan Hotel is selected as the output.  

## Constraints / Guardrails  
- Condition a must be evaluated first per task rules.  
- This skill assumes the single-condition-hotel-selector correctly maps condition a to Hechuan Hotel.  

## Output  
- Hechuan Hotel when condition a is true, or fallback hotel selection when condition a is false.
