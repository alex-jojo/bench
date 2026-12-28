---
name: HT-ht09-h05
description: |
  Select Songting Hotel when the hotel arrival time is at or after 22:00 on the check-in date (condition d is true), with a fallback to Hechuan Hotel when train arrival (condition b) is true.
---

# HT-ht09-h05: Hotel Selection Based on Arrival Time and Train Travel

## Purpose  
Select the appropriate hotel based on arrival time and train travel conditions, with a priority for train arrival scenarios.

## When to Use  
- When condition **d** (arrival at or after 22:00) is true.  
- When condition **b** (train arrival) is true, override the default to Hechuan Hotel.  

## Inputs / Expected Context  
- Condition **d** (arrival time) and **b** (train arrival) are evaluated.  
- Other conditions (a, c, e, f) are irrelevant in this case.  

## Workflow  
1. Check if the lead guest's final intercity leg is a train (condition **b** is true).  
   [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel selection]  
2. If condition **b** is true, delegate to the Hechuan Hotel skill.  
3. If condition **b** is false, check if the hotel arrival time is at or after 22:00 on the check-in date (condition **d** is true).  
4. If condition **d** is true, select **Songting Hotel**.  
5. If neither condition is true, apply the default (Songting Hotel).  

## Verification  
- Confirm the lead guest's arrival method and time match the criteria for condition **b** or **d**.  
- Validate that the reuse reference for condition **b** is correctly applied when relevant.  

## Constraints / Guardrails  
- Only applies when condition **d** is true and condition **b** is false.  
- Overrides the default only when condition **b** is explicitly true.  

## Output  
**Songting Hotel** is selected when condition **d** is true, or **Hechuan Hotel** when condition **b** is true.
