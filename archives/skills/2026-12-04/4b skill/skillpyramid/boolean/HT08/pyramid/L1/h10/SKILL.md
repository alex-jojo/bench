---
name: HT-ht08-h10
description: |
  Select Hechuan Hotel when the lead guest's first visit (e) and arrival at or after 22:00 (d) are both true, after checking for train arrival (b) via reuse.
---

# Hechuan Hotel Selection (e and d)

## Purpose  
Select Hechuan Hotel specifically when the lead guest is visiting for the first time (e = true) and arrives at or after 22:00 (d = true), after confirming train arrival (b) does not override this rule.

## When to Use  
- When condition b (train arrival) is false  
- When e (first visit) and d (arrival time) are both true  
- When condition b is not the first true condition in evaluation

## Inputs / Expected Context  
- Condition b (train arrival) is false  
- Condition e (first visit) is true  
- Condition d (arrival time) is true  
- Other conditions (a, c, f) are irrelevant or false

## Workflow  
1. Check if condition b (train arrival) is true.  
   [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel]  
2. If condition b is false, check if e (first visit) and d (arrival time) are both true.  
3. If both e and d are true, select **Hechuan Hotel** as the contract hotel.  
4. If either e or d is false, apply other conditions (a, c, f) as per original logic.

## Verification  
- Confirm condition b is false before evaluating e and d.  
- Verify e and d are both true to trigger Hechuan selection.  
- Ensure the reuse reference correctly delegates to Yunbo Hotel when condition b is true.

## Constraints / Guardrails  
- Only applicable when condition b is false.  
- Overrides do not apply if condition b is true.  
- Preserves original e and d logic when condition b is false.  
- Does not conflict with train-arrival-to-yunbo-hotel skill when condition b is true.

## Output  
**Hechuan Hotel** when e (first visit) and d (arrival time) are both true, after confirming condition b (train arrival) is false.
