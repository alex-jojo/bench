---
name: HT-ht11-h09
description: |
  **Skill:** When a meeting starts strictly before 09:00 on the morning after check-in (condition **a** is true), the **Yunbo Hotel** is selected. This is confirmed in the given instance where **a** is true (meeting at 08:30), and the correct label is **Yunbo Hotel**. However, this is an untested possibility and may not generalize to all cases.
---

# HT-ht11-h09: Meeting Time and Hotel Selection  

## Purpose  
Determine the contract hotel based on the meeting start time relative to check-in.  

## When to Use  
- Condition a (meeting before 09:00) is true  
- Conditions b (train arrival) and d (arrival after 22:00) are true (when condition a is false)  

## Inputs / Expected Context  
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.  
- Condition b: Lead guest’s final intercity leg is a train.  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: a | provides: Hotel selection logic]  
   - The shared skill evaluates conditions in priority order (a → b → c → d) and delegates to specialized skills when applicable.  
2. If condition a is true, the shared skill selects **Yunbo Hotel** as per the given instance.  
3. If condition a is false, the shared skill checks conditions b and d, and delegates to the train-arrival-late-check-in skill when applicable.  

## Verification  
- Confirm condition a is true for Yunbo Hotel selection.  
- Validate that the shared skill evaluates conditions in priority order and delegates to the train-arrival-late-check-in skill when conditions b and d are true.  

## Constraints / Guardrails  
- Only applies when condition a is true or conditions b and d are true (with a false).  
- Overrides other conditions (c, e, f) if they are false but not the first true condition.  

## Output  
**Yunbo Hotel** (selected when condition a is true, or when conditions b and d are true with a false).
