---
name: HT-ht09-h15
description: |
  Determine the correct hotel based on conditions, incorporating the subset skill for train arrivals.
---

# HT-ht09-h15: Hotel Selection with Subset Logic

## Purpose  
Select the appropriate hotel based on the lead guest's conditions, incorporating the subset skill for train arrivals.

## When to Use  
- When the lead guest's final intercity leg is a train (condition **b** is true).  
- When no other conditions (a, c, d, e, f) override this rule.  

## Inputs / Expected Context  
- Condition **b** (train arrival) is true.  
- Other conditions (a, c, d, e, f) are evaluated in order of priority.  

## Workflow  
1. Check if the lead guest's final intercity leg is a train (condition **b** is true).  
2. [reuse skill: HT-ht09-h01 | when: condition b is true | provides: Hechuan Hotel selection]  
3. If **b** is false, evaluate the next applicable condition (a, c, d, e, f) in sequence.  
4. Use the first true condition to determine the hotel selection.  

## Verification  
- Confirm the lead guest's arrival method matches the train criteria.  
- Validate that no other conditions (e.g., a, d) conflict with the subset skill.  

## Constraints / Guardrails  
- Only applies when condition **b** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Hechuan Hotel** is selected when the lead guest arrives by train.
