---
name: ht03-h05
description: |
  Determines the correct hotel for instance H05 by evaluating conditions a → c → d → e → f and selecting the hotel mapped to the first true condition, with specific guidance for condition a
---

# HT-ht03-h05 Hotel Selection

## Purpose
Selects the correct contract hotel for instance H05 by evaluating conditions in priority order (a → c → d → e → f) and applying condition-specific hotel mappings, with explicit guidance for condition a.

## When to Use
- For instance H05 where a meeting starts before 09:00 on the day after check-in
- When conditions a, c, d, e, and f need to be evaluated in priority order
- When the first true condition determines the hotel selection

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting schedule (condition a)
- Trip duration (condition c)
- Arrival time (condition d)
- First visit status (condition e)
- Party size (condition f)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a → c → d → e → f | provides: priority-based hotel selection]
2. For condition a (meeting before 09:00):  
   - If true, select the hotel mapped to condition a (not Qinglan Hotel)  
   - If false, proceed to evaluate condition c  
3. For condition c (three consecutive nights):  
   - If true, select the hotel mapped to condition c  
   - If false, proceed to evaluate condition d  
4. For condition d (arrival at or after 22:00):  
   - If true, select the hotel mapped to condition d  
   - If false, proceed to evaluate condition e  
5. For condition e (first visit):  
   - If true, select the hotel mapped to condition e  
   - If false, proceed to evaluate condition f  
6. For condition f (party size ≥ 2):  
   - If true, select the hotel mapped to condition f  
   - If all conditions false, default to Qinglan Hotel  

## Verification
- Confirm the hotel mapped to the first true condition is selected  
- Ensure Qinglan Hotel is default when all conditions are false  
- Validate that condition a-specific hotels are prioritized over defaults  

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order (a → c → d → e → f)  
- Cannot override confirmed mappings from specific condition rules  
- Default applies only when all conditions (a, c, d, e, f) are false  
- Must reference condition-specific hotel mappings from implementing skills
