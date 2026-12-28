---
name: HT-ht09-h06
description: |
  Select the hotel based on the first true condition (a, b, c, d, e, f) and reuse the select-hechuan-on-train-arrival skill when condition b is true.
---

# HT-ht09-h06: Hotel Selection Based on First True Condition

## Purpose  
Select the hotel based on the first true condition (a, b, c, d, e, f) and reuse the select-hechuan-on-train-arrival skill when condition b is true.

## When to Use  
- When the first true condition (a, b, c, d, e, f) is met.  
- When condition b (train arrival) is true, reuse the select-hechuan-on-train-arrival skill.

## Inputs / Expected Context  
- Conditions a, b, c, d, e, f (truth values).  
- The lead guest's intercity leg method (train, flight, etc.).  

## Workflow  
1. Check if condition **a** (meeting before 09:00) is true.  
   - If true, select the hotel based on **a**'s criteria.  
2. Else, check if condition **b** (train arrival) is true.  
   - If true, reuse the [reuse skill: select-hechuan-on-train-arrival | when: train arrival | provides: Hechuan Hotel].  
3. Else, check condition **c** (≥3 nights).  
   - If true, select the hotel based on **c**'s criteria.  
4. Else, check condition **d** (arrival ≥22:00).  
   - If true, select the hotel based on **d**'s criteria.  
5. Else, check condition **e** (first visit).  
   - If true, select the hotel based on **e**'s criteria.  
6. Else, check condition **f** (≥2 people).  
   - If true, select the hotel based on **f**'s criteria.  

## Verification  
- Confirm the first true condition is correctly evaluated.  
- Validate that the reuse reference for condition **b** is applied when train arrival is true.  

## Constraints / Guardrails  
- Only apply the reuse reference for condition **b** when it is true and no higher-priority condition (e.g., **a**) is met.  
- Ensure no conflicting rules override the shared part for condition **b**.  

## Output  
The hotel is selected based on the first true condition (a, b, c, d, e, f) or via the reuse reference for condition **b** (train arrival).
