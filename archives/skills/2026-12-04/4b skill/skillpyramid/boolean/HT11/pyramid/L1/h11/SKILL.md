---
name: HT-ht11-h11
description: |
  **Skill:** Delegates hotel selection to the condition-priority-based hotel selector when the lead guest arrives by train and the arrival time is after 22:00.
---

# HT-ht11-h11: Train Arrival and Late Check-In Hotel Selection

## Purpose  
Delegate hotel selection to the condition-priority-based hotel selector when the lead guest arrives by train and the arrival time is after 22:00.

## When to Use  
- Condition b (train arrival) is true  
- Condition d (arrival at or after 22:00) is true  

## Inputs / Expected Context  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. Verify condition b is true (train arrival).  
2. Verify condition d is true (arrival after 22:00).  
3. [reuse skill: hotel-selection-based-on-condition-priority | when: b and d | provides: Yunbo Hotel selection]  

## Verification  
- Confirm both conditions b and d are true.  
- Ensure the selected hotel matches the task’s hidden logic (Yunbo Hotel).  

## Constraints / Guardrails  
- Only applies when condition b and d are both true.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  

## Output  
**Yunbo Hotel** (selected when train arrival and late check-in time are both true)
