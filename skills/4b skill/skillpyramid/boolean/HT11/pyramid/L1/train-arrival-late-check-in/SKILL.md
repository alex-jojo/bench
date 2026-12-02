---
name: train-arrival-late-check-in
description: |
  Hotel selection when lead guest arrives by train (condition b) and arrival is after 22:00 (condition d), delegating to higher-level condition-priority logic.
---

# Train Arrival and Late Check-In Hotel Selection  

## Purpose  
Determine the contract hotel when the lead guest arrives by train and the arrival time is after 22:00, delegating to higher-level condition-priority logic for comprehensive evaluation.

## When to Use  
- Condition b (train arrival) is true  
- Condition d (arrival at or after 22:00) is true  

## Inputs / Expected Context  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. Verify condition b is true (train arrival).  
2. Verify condition d is true (arrival after 22:00).  
3. [reuse skill: hotel-selection-based-on-condition-priority | when: b and d | provides: Condition-priority hotel selection]  

## Verification  
- Confirm both conditions b and d are true.  
- Ensure the higher-level skill handles priority evaluation and overrides other conditions.  

## Constraints / Guardrails  
- Only applies when condition b and d are both true.  
- Delegates to higher-level logic for comprehensive condition evaluation.  

## Output  
Hotel selected based on higher-level condition-priority logic (Yunbo Hotel when b/d true, or default otherwise).
