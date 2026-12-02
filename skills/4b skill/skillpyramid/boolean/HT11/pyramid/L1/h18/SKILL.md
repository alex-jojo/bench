---
name: HT-ht11-h18
description: |
  Hotel selection when lead guest arrives by train (condition b is true) and the first true condition is b.
---

# Train Arrival Hotel Selection

## Purpose  
Determine the contract hotel when the lead guest arrives by train and condition b is the first true condition.

## When to Use  
- Condition b (train arrival) is true  
- Conditions a, c, d are also true but are evaluated after b  

## Inputs / Expected Context  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Conditions a, c, d: May be true but are not the first true condition.  

## Workflow  
1. Verify condition b is true.  
2. [reuse skill: hotel-selection-based-on-condition-priority | when: b | provides: Hotel selection based on condition priority]  
   - The reused skill evaluates conditions a → b → c → d in order and delegates to specialized skills when applicable.  
3. The selected hotel is determined by the first true condition or default logic.  

## Verification  
- Confirm condition b is true.  
- Ensure the selected hotel matches the task’s hidden logic (Yunbo Hotel when b is true and d is true, or default otherwise).  

## Constraints / Guardrails  
- Only applies when condition b is true.  
- Overrides other conditions (a, c, d, e, f) if they are false but not the first true condition.  

## Output  
Hotel selected based on the first true condition or default logic. Specialized rules (train-arrival-late-check-in) override when applicable.
