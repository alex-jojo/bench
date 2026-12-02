---
name: HT-ht08-h05
description: |
  Select Yunbo Hotel based on validated condition rules and reuse train arrival logic.
---

# HT-ht08-h05: Hotel Selection with Train Arrival Reuse

## Purpose  
Apply validated condition-based hotel selection, delegating train arrival logic to a specialized skill.

## When to Use  
- When conditions a-f are evaluated in sequence  
- When condition b (train arrival) is true, delegate to train-arrival-to-yunbo-hotel  
- When condition b is the first true condition in the evaluation sequence  

## Inputs / Expected Context  
- Condition b (train arrival) status  
- Other conditions (a, c, d, e, f) as per evaluation sequence  
- Reuse reference to train-arrival-to-yunbo-hotel when applicable  

## Workflow  
1. Evaluate conditions a, b, c, d, e, f in order  
2. [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: selecting Yunbo Hotel]  
3. If condition b is true and first valid criterion, use Yunbo Hotel  
4. Otherwise, apply remaining conditions and default logic  

## Verification  
- Confirm condition b is true (train arrival) and reuse reference is triggered  
- Ensure hotel selection aligns with validated train arrival rule  
- Validate other conditions are correctly evaluated when b is false  

## Constraints / Guardrails  
- Only reuse train-arrival-to-yunbo-hotel when condition b is true  
- Overrides other conditions if b is the first true criterion  
- Does not apply to flights, buses, or cars (condition b is false)  

## Output  
**Yunbo Hotel** when lead guest arrives by train (condition b is true), otherwise per condition-based logic
