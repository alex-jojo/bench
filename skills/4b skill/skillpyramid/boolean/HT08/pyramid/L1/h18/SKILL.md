---
name: HT-ht08-h18
description: |
  **Skill:** When the default condition (d) is true (arrival at or after 22:00 on check-in date), the hotel is selected based on the lead guest's first visit status (e) and group size (f). This skill delegates to the train-arrival-to-yunbo-hotel skill when condition b (train arrival) is true.
---

# HT-ht08-h18: Default Hotel Selection with Train Override

## Purpose  
Select Hechuan Hotel under default conditions (d true, e/f false) while delegating to the train-arrival-to-yunbo-hotel skill when the lead guest arrives by train (condition b is true).

## When to Use  
- When the default condition (d) is true (arrival at or after 22:00 on check-in date)  
- When condition b (train arrival) is true and is the first valid condition in the evaluation sequence  
- When e is false (visited before) and f is false (single traveler)  

## Inputs / Expected Context  
- Condition d (arrival at or after 22:00 on check-in date) is true  
- Condition b (train arrival) is true or false  
- Other conditions (a, c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. If true, delegate to [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection].  
3. If false, proceed to check condition d (arrival at or after 22:00 on check-in date).  
4. If d is true, evaluate e (first visit) and f (group size).  
5. If e is false and f is false, select **Hechuan Hotel** as the contract hotel.  

## Verification  
- Confirm condition b is true (train arrival) and that the train-arrival-to-yunbo-hotel skill is used.  
- Verify that Hechuan Hotel is selected when d is true, e is false, and f is false.  

## Constraints / Guardrails  
- Only applies when condition b is false and d is true.  
- Delegates to train-arrival-to-yunbo-hotel skill exclusively when condition b is true.  
- Does not override other conditions if b is false and d is true.  
- Ensures train arrivals are prioritized over default logic per the validated rule.  

## Output  
**Yunbo Hotel** when condition b (train arrival) is true.  
**Hechuan Hotel** when d is true, e is false, and f is false.
