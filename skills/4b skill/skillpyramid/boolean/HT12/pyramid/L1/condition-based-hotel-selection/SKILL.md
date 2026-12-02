---
name: Condition-Based Hotel Selection
description: |
  A high-level skill for selecting hotels based on sequential evaluation of criteria (a, b, c, d, e, f) in priority order.
---

# Condition-Based Hotel Selection  

## Purpose  
Select a hotel based on the first true condition (a, b, c, d, e, f) evaluated in priority order, with the default applied if no conditions are met.  

## When to Use  
- When determining a hotel for a business trip based on specific criteria.  
- When conditions (a, b, c, d, e, f) are evaluated in order of priority.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
1. [reuse skill: ConditionEvaluator | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]  

## Verification  
- Confirm the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
