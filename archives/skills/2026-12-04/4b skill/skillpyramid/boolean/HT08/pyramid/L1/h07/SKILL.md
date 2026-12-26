---
name: HT-ht08-h07
description: |
  Determine the contract hotel based on evaluated conditions, with specific overrides for train arrivals.
---

# HT-ht08-h07

## Purpose  
Determine the contract hotel based on evaluated conditions, with specific overrides for train arrivals.

## When to Use  
- When conditions a, b, c, d, e, f are evaluated in sequence.  
- When condition b (train arrival) is true and the first valid criterion.

## Inputs / Expected Context  
- Condition b (train arrival) is true  
- Other conditions (a, c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
   [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection]  
2. If condition b is false, evaluate subsequent conditions (a, c, d, e, f) in order.  

## Verification  
- Confirm condition b is true (train arrival) and delegate to the train-arrival skill.  
- Ensure the selected hotel matches the validated rule for train arrivals.  

## Constraints / Guardrails  
- Only applicable when condition b is true.  
- Overrides other conditions if b is the first true condition.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Yunbo Hotel** when the lead guest arrives by train (condition b is true).  
**Other hotels** based on subsequent conditions if train arrival is not the first valid criterion.
