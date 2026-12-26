---
name: hotel-selection-based-on-condition-priority
description: |
  Reusable logic for evaluating trip conditions in priority order and delegating to specialized skills for train-arrival-late-check-in scenarios.
---

# Hotel Selection Based on Condition Priority  

## Purpose  
Evaluate trip conditions (a, b, c, d) in order of priority and delegate to the train-arrival-late-check-in skill when conditions b and d are both true.  

## When to Use  
- Condition a (meeting before 09:00) is true  
- Conditions b (train arrival) and d (arrival after 22:00) are both true  
- Condition c (three+ nights) is true  
- Default condition d (arrival at or after 22:00) is true  

## Inputs / Expected Context  
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.  
- Condition b: Lead guest arrives by train (high-speed or conventional).  
- Condition c: Booking covers at least three consecutive nights.  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. Check if condition a is true. If true, select hotel based on a's criteria.  
2. If a is false, check if conditions b and d are both true:  
   [reuse skill: train-arrival-late-check-in | when: b and d | provides: Yunbo Hotel selection]  
3. If b/d are false, check if condition c is true. If true, select hotel based on c's criteria.  
4. If c is false, check if condition d is true. If true, select hotel based on d's criteria.  
5. If none are true, apply default hotel selection logic.  

## Verification  
- Confirm conditions are evaluated in order (a → b → c → d).  
- Ensure the train-arrival-late-check-in skill is used only when conditions b and d are both true.  
- Validate that the first true condition dictates the hotel selection.  

## Constraints / Guardrails  
- Only applies when conditions are evaluated in priority order.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  
- train-arrival-late-check-in is only used when conditions b and d are both true.  

## Output  
Hotel selected based on the first true condition or default logic. Specialized rules (train-arrival-late-check-in) override when applicable.
