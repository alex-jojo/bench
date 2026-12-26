---
name: HT-ht08-h01
description: |
  **Skill Extracted:**
---

If the lead guest arrives by train (condition b is true), delegate to the train-arrival-to-yunbo-hotel skill to select Yunbo Hotel. This ensures consistent application of the validated rule for train arrivals.

# HT-ht08-h01: Train Arrival Hotel Selection

## Purpose  
Determine the contract hotel when the lead guest arrives by train, delegating to a specialized skill for consistent execution.

## When to Use  
- When condition b (train arrival) is true  
- When condition b is the first true condition in the evaluation sequence  

## Inputs / Expected Context  
- Condition b (train arrival) is true  
- Other conditions (a, c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection]  
3. The specialized skill handles the hotel selection logic per the validated rule.  

## Verification  
- Confirm condition b is true (train arrival).  
- Ensure the reuse reference correctly delegates to the train-arrival-to-yunbo-hotel skill.  

## Constraints / Guardrails  
- Only applicable when condition b is true.  
- Overrides other conditions if b is the first true condition.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Yunbo Hotel** when the lead guest arrives by train (condition b is true).
