---
name: HT-ht05-h04
description: |
  Selects the appropriate hotel based on trip conditions, prioritizing train arrivals (condition b) via reuse of the train-arrival-hechuan skill.
---

# HT-ht05-h04 Rewritten

## Purpose
Selects the appropriate hotel based on trip conditions, prioritizing train arrivals (condition b) via reuse of the train-arrival-hechuan skill.

## When to Use
When evaluating hotel selection for a business trip, prioritize condition b (train arrival) over other conditions. If condition b is true, use the train-arrival-hechuan skill; otherwise, proceed with standard condition checks.

## Inputs / Expected Context
- Condition b: True (train arrival) → reuse train-arrival-hechuan skill
- Condition a: True (meeting before 09:00)
- Other conditions (c, d, e, f) may be true or false

## Workflow
1. Evaluate if condition b (train arrival) is true  
   [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel selection]  
2. If condition b is false, check if condition a (meeting before 09:00) is true  
   - If true, select Songting Hotel  
   - If false, delegate to other conditions or default  

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)  
- Verify the selected hotel matches Hechuan Hotel when condition b is true  
- Ensure condition a is prioritized when condition b is false  

## Constraints / Guardrails
- Only applies when condition b is true (reuse train-arrival-hechuan skill)  
- Takes precedence over other conditions (a, c, d, e, f) when applicable  
- Does not conflict with other conditions that may also be true  

## Output
Hechuan Hotel (when condition b is true) or Songting Hotel (when condition a is true and condition b is false)
