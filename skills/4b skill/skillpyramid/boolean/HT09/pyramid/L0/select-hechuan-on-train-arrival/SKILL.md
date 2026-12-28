---
name: select-hechuan-on-train-arrival
description: |
  Select Hechuan Hotel when the lead guest arrives by train (condition b is true)
---

# Select Hechuan Hotel on Train Arrival  

## Purpose  
Select the Hechuan Hotel when the lead guest's final intercity leg is a train, as confirmed by the task rules.  

## When to Use  
- When condition **b** (train arrival) is true.  
- When no other conditions (a, c, d, e, f) override this rule.  

## Inputs / Expected Context  
- Condition **b** (train arrival) is true.  
- Other conditions (a, c, d, e, f) are irrelevant in this case.  

## Workflow  
1. Check if the lead guest's final intercity leg is a train (condition **b** is true).  
2. If true, select **Hechuan Hotel** as the required hotel.  
3. Delegates to the reuse reference for condition **b**.  

## Verification  
- Confirm the lead guest's arrival method matches the train criteria.  
- Validate that no other conditions (e.g., a, d) conflict with this rule.  

## Constraints / Guardrails  
- Only applies when condition **b** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Hechuan Hotel** is selected when the lead guest arrives by train.
