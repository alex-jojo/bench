---
name: HT-ht11-h04
description: |
  Selects Hechuan Hotel when the booking meets either condition c (three consecutive nights) or condition b (train arrival), as determined by the shared hotel selection logic.
---

# HT-ht11-h04 Rewritten Skill

## Purpose  
Applies the shared Hechuan Hotel selection logic based on conditions c (three consecutive nights) or b (train arrival).

## When to Use  
- When the shared hotel selection logic (conditions c or b) is true.  
- Overrides other conditions (e.g., condition a) if the shared logic applies.

## Inputs / Expected Context  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  

## Workflow  
1. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: conditions c or b are true | provides: Hechuan Hotel selection logic]  
2. The shared logic checks conditions c or b first.  
3. If either condition is true, select Hechuan Hotel.  
4. If neither condition is true, default to other hotel selection rules.

## Verification  
- Confirm that the shared logic evaluates conditions c or b correctly.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.

## Constraints / Guardrails  
- Only applies when the shared logic (conditions c or b) is true.  
- Does not override other conditions (e.g., condition a, d, e, f) if they are also true.  
- Assumes the shared logic is correctly implemented and validated.

## Output  
The contract hotel is **Hechuan Hotel**.
