---
name: HT-ht11-h01
description: |
  Selects Hechuan Hotel when condition c (three consecutive nights) is true, leveraging shared logic for conditions c or b.
---

# HT-ht11-h01 Rewritten

## Purpose  
Selects the Hechuan Hotel when the booking meets condition c (three consecutive nights) and delegates to a shared logic for broader condition checks.

## When to Use  
- Condition c (booking covers at least three consecutive nights) is true.  
- The shared logic for conditions c or b is applicable.  

## Inputs / Expected Context  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Other conditions (a, d, e, f) as defined in the task rules.  

## Workflow  
1. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: c = true | provides: Hechuan Hotel selection logic]  
2. If the shared skill's logic returns Hechuan Hotel, confirm the selection.  
3. If the shared skill's logic does not apply (e.g., c = false and b = false), default to other hotel selection rules.  

## Verification  
- Confirm that condition c is true and the shared skill is triggered.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition c is true.  
- Delegates to the shared skill for broader condition checks (c or b).  
- Does not override other conditions (e.g., a, d, e, f) if they are also true.  
- Assumes the shared skill's logic correctly handles c or b as defined.  

## Output  
The contract hotel is **Hechuan Hotel** when condition c is true.
