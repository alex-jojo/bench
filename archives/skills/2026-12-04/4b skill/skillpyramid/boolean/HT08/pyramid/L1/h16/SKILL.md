---
name: HT-ht08-h16
description: |
  Rewritten skill delegating train arrival logic to a reusable rule
---

# HT-ht08-h16 Rewritten

## Purpose  
Applies hotel selection logic with delegated train arrival handling

## When to Use  
- When evaluating hotel contracts based on arrival conditions  
- Specifically when condition b (train arrival) is true  

## Inputs / Expected Context  
- Condition b (train arrival) status  
- Other conditions (a, c, d, e, f) for fallback logic  
- Booking details including arrival time and method  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel]  
3. If condition b is false, evaluate remaining conditions (a, c, d, e, f) in order.  
4. If no conditions apply, default to Songting Hotel.  

## Verification  
- Confirm condition b is true (train arrival) and skill delegates correctly.  
- Validate fallback logic for non-train arrivals.  

## Constraints / Guardrails  
- Only applies when condition b is true.  
- Delegates to train-arrival-to-yunbo-hotel when condition b is first true.  
- Maintains original condition evaluation order for non-train cases.  

## Output  
Yunbo Hotel for train arrivals; Qinglan Hotel for late arrivals; Songting Hotel as default.
