---
name: HT-ht08-h14
description: |
  Select the contract hotel based on the first true condition (a, b, or c), with prioritization for condition b when applicable.
---

# HT-ht08-h14

## Purpose  
Select the contract hotel based on the first true condition (a, b, or c), with prioritization for condition b when applicable.

## When to Use  
- When the lead guest's intercity leg is a train (condition b is true)  
- When condition a is true (meeting before 09:00)  
- When condition b is the first true condition in the evaluation sequence  

## Inputs / Expected Context  
- Condition a (meeting before 09:00)  
- Condition b (train arrival)  
- Other conditions (c, d, e, f)  

## Workflow  
1. Check if condition b (train arrival) is true.  
   [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection]  
2. If condition b is false, check if condition a (meeting before 09:00) is true.  
3. If condition a is true, select **Songting Hotel**.  
4. If condition a is false, evaluate remaining conditions (c, d, e, f) in order.  

## Verification  
- Confirm condition b is true (train arrival) or condition a is true (meeting before 09:00).  
- Ensure the selected hotel matches the validated rule for train arrivals or the original condition a logic.  

## Constraints / Guardrails  
- Only applicable when condition b is true (train arrival) or condition a is true (meeting before 09:00).  
- Overrides other conditions if b is the first true condition.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Yunbo Hotel** when the lead guest arrives by train (condition b is true), or **Songting Hotel** when condition a is true.
