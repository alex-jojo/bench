---
name: HT-ht05-h16
description: |
  Selects hotel based on first true condition, with train arrivals delegating to reusable logic.
---

# HT-ht05-h16 Rewritten

## Purpose
Selects hotel based on first true condition, with train arrivals delegating to reusable logic.

## When to Use
When evaluating hotel selection, prioritize train arrivals (condition b) via reusable logic.

## Inputs / Expected Context
- Condition b: True (train arrival)
- Other conditions (a, c, d, e, f) may be true or false, but condition b takes precedence

## Workflow
1. Evaluate if condition b (train arrival) is true  
2. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel for train arrivals]  
3. If condition b is false, delegate to other conditions or default

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)  
- Verify the selected hotel matches Hechuan Hotel in the itinerary  

## Constraints / Guardrails
- Only applies when condition b is true  
- Takes precedence over other conditions (a, c, d, e, f) when applicable  
- Does not conflict with other conditions that may also be true  

## Output
Hotel selection based on first true condition, with train arrivals using Hechuan Hotel via reusable logic
