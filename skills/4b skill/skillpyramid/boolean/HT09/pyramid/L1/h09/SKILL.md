---
name: HT-ht09-h09
description: |
  Determines the correct hotel by delegating to the train-arrival-specific rule when condition b is true.
---

# HT-HT09-H09: Hotel Selection with Train Arrival Rule

## Purpose  
Delegate hotel selection to the train-arrival-specific rule when condition b is true.

## When to Use  
- When condition **b** (train arrival) is true.  
- When no other conditions (a, c, d, e, f) override this rule.  

## Inputs / Expected Context  
- Condition **b** (train arrival) is true.  
- Other conditions (a, c, d, e, f) are irrelevant in this case.  

## Workflow  
1. Check if the lead guest's final intercity leg is a train (condition **b** is true).  
2. [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel]  
3. Delegate hotel selection to the trained rule.  

## Verification  
- Confirm the lead guest's arrival method matches the train criteria.  
- Validate that no other conditions (e.g., a, d) conflict with this rule.  

## Constraints / Guardrails  
- Only applies when condition **b** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Hechuan Hotel** is selected when the lead guest arrives by train via the train-arrival rule.
