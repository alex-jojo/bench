---
name: HT-ht10-h07
description: |
  Selects Qinglan Hotel when the booking covers three consecutive nights (c), using a reusable condition-evaluation framework.
---

# HT-ht10-h07 - Qinglan Hotel Selector

## Purpose  
Select **Qinglan Hotel** when condition **c** (three consecutive nights) is true, using a shared condition-evaluation pattern.

## When to Use  
- When evaluating hotel selection for a business trip.  
- When condition **c** (three consecutive nights) is explicitly true.  

## Inputs / Expected Context  
- The specific condition (**c**) to evaluate.  
- The hotel associated with the condition (**Qinglan Hotel**).  
- The full set of conditions (a-f) for fallback logic if the primary condition is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: c | provides: select Qinglan Hotel]  
2. If condition **c** is true, the shared skill selects **Qinglan Hotel** and overrides other conditions.  
3. If condition **c** is false, defer to the next condition in the hierarchy or the default hotel selection.  

## Verification  
- Confirm **c** (three consecutive nights) is true.  
- Validate that **Qinglan Hotel** is selected as the output via the shared skill.  

## Constraints / Guardrails  
- The condition **c** must be evaluated in the correct order per task rules.  
- This skill does not handle scenarios where **c** is false.  

## Output  
- **Qinglan Hotel** when condition **c** is true, otherwise fallback to default logic.
