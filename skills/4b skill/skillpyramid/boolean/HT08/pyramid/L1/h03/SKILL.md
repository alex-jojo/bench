---
name: HT-ht08-h03
description: |
  Evaluate hotel selection based on trip itinerary conditions, with reuse of train-arrival-to-yunbo-hotel when applicable.
---

# Hotel Selection Based on Itinerary Conditions

## Purpose  
Evaluate hotel selection criteria from the trip itinerary, delegating train arrival logic to a specialized skill.

## When to Use  
- When assessing hotel selection based on trip itinerary conditions  
- Specifically when the lead guest arrives by train (condition b is true)  

## Inputs / Expected Context  
- Itinerary details including check-in date/time, travel mode (train/flight/bus), and meeting times  
- All six conditions (a, b, c, d, e, f) evaluated in sequence  

## Workflow  
1. Check if condition a (meeting before 09:00) is true.  
2. If false, check if condition b (train arrival) is true.  
   [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: select Yunbo Hotel]  
3. If condition b is false, check if condition d (arrival at or after 22:00) is true.  
4. Evaluate remaining conditions (c, e, f) in order.  
5. Select hotel based on first true condition.  

## Verification  
- Confirm condition b is true (train arrival) and that Yunbo Hotel is selected.  
- Validate that other conditions (a, d, etc.) are correctly evaluated when b is false.  

## Constraints / Guardrails  
- Only applies when condition b is true; overrides other conditions if b is first true.  
- Does not apply to flights, buses, or cars (condition b is false).  
- Preserves original logic for non-train arrivals.  

## Output  
Hotel selection based on first true condition, with Yunbo Hotel prioritized for train arrivals.
