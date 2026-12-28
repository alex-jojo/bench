---
name: HT-ht09-h04
description: |
  Determines the correct hotel based on the first true condition, with a reuse reference for train arrival scenarios.
---

# HT-ht09-h04: Hotel Selection Logic

## Purpose  
Select the appropriate hotel based on the first true condition, with a delegated check for train arrivals.

## When to Use  
- When evaluating conditions a, b, c, d, e, f in order.  
- Specifically, when condition b (train arrival) is true, delegate to the specialized train-arrival rule.

## Inputs / Expected Context  
- Condition values for a, b, c, d, e, f.  
- The lead guest's arrival method and timing.  

## Workflow  
1. Evaluate conditions a, b, c, d, e, f in sequence.  
2. If condition **b** (train arrival) is true:  
   [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel selection]  
3. If condition **d** (arrival after 22:00) is true:  
   Select a hotel that accommodates late arrivals.  
4. If no conditions apply, default to the company’s standard hotel policy.  

## Verification  
- Confirm the lead guest's arrival method matches the train criteria.  
- Validate that no other conditions override the train-arrival rule.  

## Constraints / Guardrails  
- Only applies when condition **b** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
The hotel is selected based on the first true condition, with Hechuan Hotel prioritized for train arrivals.
