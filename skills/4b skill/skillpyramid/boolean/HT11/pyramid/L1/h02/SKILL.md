---
name: HT-ht11-h02
description: |
  Hotel selection based on arrival conditions and visitor status.
---

# Hotel Selection Based on Arrival Conditions and Visitor Status

## Purpose  
Determine the contract hotel based on arrival conditions, visitor status, and group size.

## When to Use  
- Conditions a, b, c, d, e, f are evaluated in order.  
- If conditions b (train arrival) and d (arrival after 22:00) are both true, use the hotel-selection-based-on-condition-priority skill.  
- Otherwise, follow the standard logic for hotel selection.

## Inputs / Expected Context  
- Condition a: Meeting before 09:00.  
- Condition b: Train arrival (high-speed or conventional).  
- Condition c: At least 3 consecutive nights.  
- Condition d: Arrival after 22:00 on check-in date.  
- Condition e: First-time visit to destination.  
- Condition f: At least 2 people on trip.  

## Workflow  
1. Evaluate condition a (meeting before 09:00).  
2. If condition a is true, select hotel based on meeting timing.  
3. Else, evaluate condition b (train arrival).  
4. If condition b is true and condition d (arrival after 22:00) is also true:  
   [reuse skill: hotel-selection-based-on-condition-priority | when: train arrival and late check-in | provides: Yunbo Hotel selection]  
5. Else, evaluate condition c (3+ nights).  
6. If condition c is true, select hotel based on stay duration.  
7. Else, evaluate condition d (arrival after 22:00).  
8. If condition d is true and condition e (first visit) is also true:  
   Select **Qinglan Hotel**.  
9. Else, evaluate condition e (first visit).  
10. If condition e is true and condition f (at least 2 people) is false:  
    Select **Hechuan Hotel**.  
11. Else, select **Songting Hotel** based on remaining criteria.

## Verification  
- Confirm conditions are evaluated in order.  
- Ensure the hotel-selection-based-on-condition-priority skill is used only when conditions b and d are both true.  
- Validate hotel selection aligns with arrival timing, visitor status, and group size.

## Constraints / Guardrails  
- Only applies when conditions b and d are both true for the hotel-selection-based-on-condition-priority skill.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  
- All hotels are within budget and available.

## Output  
**Yunbo Hotel** (when train arrival and late check-in are true) or **Qinglan Hotel** (when arrival after 22:00 and first visit).
