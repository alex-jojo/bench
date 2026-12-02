---
name: HT-ht11-h01
description: |
  **Skill:** Select Hechuan Hotel when condition c (three consecutive nights) is true, with delegation to shared condition-priority logic for train-arrival-late-check-in scenarios.
---

# HT-ht11-h01: Hotel Selection Based on Consecutive Nights

## Purpose  
Determine the contract hotel based on the lead guest's trip conditions, leveraging shared condition-priority logic for train-arrival-late-check-in scenarios.

## When to Use  
- Condition c (three+ nights) is true  
- Conditions b (train arrival) and d (arrival after 22:00) are both true  

## Inputs / Expected Context  
- Condition c: Lead guest’s trip spans at least three consecutive nights.  
- Condition b: Lead guest arrives by train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: conditions a, b, c, d | provides: hotel selection based on first true condition or default]  
2. If the shared logic selects Yunbo Hotel via train-arrival-late-check-in, use that result.  
3. Else, select Hechuan Hotel when condition c is true and conditions b/d are false.  

## Verification  
- Confirm the shared skill evaluates conditions in priority order (a→b→c→d).  
- Ensure the train-arrival-late-check-in skill is used only when conditions b and d are both true.  
- Validate that Hechuan Hotel is selected when condition c is true and conditions b/d are false.  

## Constraints / Guardrails  
- Only applies when conditions b and d are both true or condition c is true.  
- Overrides other conditions (a, e, f) if they are false but not the first true condition.  
- Shared logic handles all condition evaluations and delegates to specialized skills when applicable.  

## Output  
**Yunbo Hotel** (when conditions b and d are true via shared logic) or **Hechuan Hotel** (when condition c is true and b/d are false).
