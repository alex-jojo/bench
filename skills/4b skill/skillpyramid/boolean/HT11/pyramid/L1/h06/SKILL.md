---
name: HT-ht11-h06
description: |
  Hotel selection based on train arrival and late check-in using shared condition-priority logic.
---

# HT-ht11-h06: Train Arrival and Hotel Selection

## Purpose  
Delegate hotel selection to the shared condition-priority skill when the lead guest arrives by train and the arrival time is after 22:00.

## When to Use  
- Condition b (train arrival) is true  
- Condition d (arrival at or after 22:00) is true  

## Inputs / Expected Context  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: b and d | provides: hotel selection based on first true condition]  

## Verification  
- Confirm both conditions b and d are true.  
- Ensure the shared skill evaluates conditions in priority order (a → b → c → d).  

## Constraints / Guardrails  
- Only applies when condition b and d are both true.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  

## Output  
**Yunbo Hotel** (selected via shared condition-priority logic when train arrival and late check-in time are both true)
