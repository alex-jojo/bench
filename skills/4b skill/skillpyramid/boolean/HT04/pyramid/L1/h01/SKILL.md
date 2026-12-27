---
name: HT-ht04-h01
description: |
  Hotel selection based on priority conditions (a, b, c, d, e, f) using shared evaluation logic for condition-based hotel assignment.
---

# Hotel Selection Based on Priority Conditions  

## Purpose  
Applies shared condition evaluation logic to determine the contract hotel based on priority rules.  

## When to Use  
- When selecting a hotel contract based on priority conditions  
- When evaluating business trip itineraries  
- When determining hotel assignments for group travel  

## Inputs / Expected Context  
- Condition a: Meeting starts before 09:00 on day after check-in  
- Condition b: Final intercity leg is train (not flight/coach)  
- Condition c: Booking covers ≥3 consecutive nights  
- Condition d: Arrival at or after 22:00 on check-in date  
- Condition e: Lead guest's first visit to destination  
- Condition f: At least two travelers on trip  

## Workflow  
1. [reuse skill: condition-evaluation-hotel-selection | when: priority conditions | provides: hotel selection]  

## Verification  
- Confirm the shared skill evaluates conditions in strict order (a-f).  
- Validate the selected hotel matches the first true condition's rule.  
- Verify the default is applied when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated in strict order (a-f).  
- Default applies only when all conditions are false.  
- Hotel selection must follow the shared skill's logic.  

## Output  
- Hotel contract based on first true condition (a-f) or default if all are false.
