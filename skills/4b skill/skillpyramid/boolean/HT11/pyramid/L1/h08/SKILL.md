---
name: HT-ht11-h08
description: |
  Determine the contract hotel based on train arrival and late check-in time, using a shared condition-priority evaluation skill for logic consistency.
---

# HT-ht11-h08: Train Arrival and Late Check-In Hotel Logic

## Purpose  
Apply hotel selection rules when the lead guest arrives by train and the arrival is after 22:00, using a shared condition-priority evaluation skill for consistent logic.

## When to Use  
- Condition b (train arrival) is true  
- Condition d (arrival at or after 22:00) is true  

## Inputs / Expected Context  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. Verify condition b is true (train arrival).  
2. Verify condition d is true (arrival after 22:00).  
3. [reuse skill: hotel-selection-based-on-condition-priority | when: b and d | provides: hotel selection logic]  
4. The contract hotel is determined by the shared skill's logic.  

## Verification  
- Confirm both conditions b and d are true.  
- Ensure the reused skill correctly applies the condition-priority evaluation and train-arrival logic.  

## Constraints / Guardrails  
- Only applies when condition b and d are both true.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  

## Output  
**Yunbo Hotel** (selected via shared condition-priority logic when train arrival and late check-in time are both true)
