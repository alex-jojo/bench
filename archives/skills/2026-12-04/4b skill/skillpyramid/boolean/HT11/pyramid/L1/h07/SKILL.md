---
name: HT-ht11-h07
description: |
  **Skill:** When condition **d** (arrival at or after 22:00 on the check-in date) is true, the hotel is **Yunbo Hotel**, but only when the lead guest arrives by train (condition b) and the arrival time is after 22:00.
---

# HT-ht11-h07: Hotel Selection for Late Check-In

## Purpose  
Determine the contract hotel when the lead guest arrives at or after 22:00 on the check-in date, specifically when the arrival is by train.

## When to Use  
- Condition d (arrival at or after 22:00 on the check-in date) is true  
- Condition b (train arrival) is true  

## Inputs / Expected Context  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. Verify condition b is true (train arrival).  
2. Verify condition d is true (arrival after 22:00).  
3. [reuse skill: hotel-selection-based-on-condition-priority | when: b and d are true | provides: Yunbo Hotel selection]  
4. If both conditions are met, the hotel is **Yunbo Hotel**.  

## Verification  
- Confirm both conditions b and d are true.  
- Ensure the selected hotel matches the task’s hidden logic (Yunbo Hotel).  

## Constraints / Guardrails  
- Only applies when condition b and d are both true.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  

## Output  
**Yunbo Hotel** (selected when train arrival and late check-in time are both true)
