---
name: HT-ht09-h01
description: |
  **Skill:** When the lead guest's final intercity leg is a train (condition **b** is true), the hotel is **Hechuan Hotel**. This follows the shared reusable rule derived from task constraints.
---

# HT-ht09-h01: Train Arrival Hotel Selection

## Purpose  
Select the Hechuan Hotel when the lead guest's final intercity leg is a train, as per the shared reusable rule.

## When to Use  
- When condition **b** (train arrival) is true.  
- When no other conditions (a, c, d, e, f) override this rule.  

## Inputs / Expected Context  
- Condition **b** (train arrival) is true.  
- Other conditions (a, c, d, e, f) are irrelevant in this case.  

## Workflow  
1. Check if the lead guest's final intercity leg is a train (condition **b** is true).  
2. [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel selection]  
3. Delegate hotel selection to the shared rule for train arrivals.  

## Verification  
- Confirm the lead guest's arrival method matches the train criteria.  
- Validate that no other conditions (e.g., a, d) conflict with this rule.  

## Constraints / Guardrails  
- Only applies when condition **b** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Hechuan Hotel** is selected when the lead guest arrives by train.
