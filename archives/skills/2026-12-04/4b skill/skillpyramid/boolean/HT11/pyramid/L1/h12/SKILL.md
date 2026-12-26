---
name: HT-ht11-h12
description: |
  Determine the contract hotel based on the first true condition (a, b, c, d) or default. Uses reuse references for complex logic.
---

# HT-ht11-h12: Hotel Selection Based on First True Condition

## Purpose  
Determine the contract hotel by evaluating the first true condition (a, b, c, d) or default. Uses reuse references for complex logic.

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
- Default: Use the fallback hotel selection logic.

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: condition evaluation | provides: hotel selection logic]  
2. If the reused skill returns a hotel, apply it directly.  
3. If no conditions are true, apply default hotel selection logic.

## Verification  
- Confirm condition a is true first and selects Songting.  
- Validate reuse reference correctly triggers Yunbo Hotel when train arrival and late check-in are true.  
- Ensure other conditions (c, e, f) are evaluated only if a, b, and d are false.

## Constraints / Guardrails  
- Only applies when condition a is true or when conditions b and d are both true.  
- Overrides other conditions (c, e, f) if they are false but not the first true condition.  
- Must respect the evaluation order of conditions (a → b → c → d → default).

## Output  
**Songting Hotel** (when condition a is true) or **Yunbo Hotel** (when train arrival and late check-in are true).
