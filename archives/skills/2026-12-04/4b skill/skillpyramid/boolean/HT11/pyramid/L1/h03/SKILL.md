---
name: HT-ht11-h03
description: |
  Hotel selection based on condition prioritization and reuse of shared logic for train-arrival-late-check-in scenarios.
---

# HT-ht11-h03: Hotel Selection with Condition Prioritization

## Purpose  
Determine the contract hotel based on the first true condition among a, b, c, or the default (d). If all conditions are false, apply the default (d) unless overridden by specific rules.

## When to Use  
- Condition a (meeting before 09:00) is true  
- Conditions b (train arrival) and d (arrival after 22:00) are both true  
- Condition c (three+ nights) is true  
- Default condition d (arrival at or after 22:00) is true  

## Inputs / Expected Context  
- Condition a: Lead guest’s meeting starts strictly before 09:00 on the morning after check-in.  
- Condition b: Lead guest arrives by train (high-speed or conventional).  
- Condition c: Booking covers at least three consecutive nights.  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: conditions a, b, c, d | provides: hotel selection]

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
