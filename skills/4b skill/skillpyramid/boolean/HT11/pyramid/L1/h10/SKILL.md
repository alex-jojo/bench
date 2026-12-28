---
name: HT-ht11-h10
description: |
  **Skill Extracted:**
---

When the booking covers at least three consecutive nights (condition **c** is true), the **Hechuan Hotel** is selected.  

# HT-ht11-h10 Rewritten

## Purpose  
Selects the Hechuan Hotel when the booking meets condition c (three consecutive nights).  

## When to Use  
- Condition c (booking covers at least three consecutive nights) is true.  

## Inputs / Expected Context  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Other conditions (a, b, d, e, f) may also be true but are not directly relevant to this specific selection.  

## Workflow  
[reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition c is true | provides: Hechuan Hotel selection based on condition c or b]  

## Verification  
- Confirm that condition c is true.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition c is true.  
- Does not override other conditions (e.g., condition a, d, e, f) if they are also true.  
- Assumes the first true condition in the ordered evaluation is c.  

## Output  
The contract hotel is **Hechuan Hotel**.
