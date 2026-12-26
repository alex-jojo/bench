---
name: ConditionEvaluator
description: |
  Evaluates conditions a-f in priority order to select hotel based on first true condition, with default applied if none are met
---

# ConditionEvaluator  

## Purpose  
Select a hotel based on the first true condition (a, b, c, d, e, f) evaluated in priority order, with the default applied if no conditions are met.  

## When to Use  
- When determining a hotel for a business trip based on specific criteria.  
- When conditions (a, b, c, d, e, f) are evaluated in order of priority.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
1. Evaluate **condition a** (meeting before 09:00 on the morning after check-in).  
2. If **a** is true, select the corresponding hotel (e.g., Songting Hotel).  
3. If **a** is false, evaluate **condition b** (train arrival).  
4. If **b** is true, select the corresponding hotel (e.g., Songting Hotel).  
5. If **b** is false, evaluate **condition c** (3+ consecutive nights).  
6. If **c** is true, select the corresponding hotel (e.g., Hechuan Hotel).  
7. If **c** is false, evaluate **condition d** (arrival at or after 22:00).  
8. If **d** is true, select the corresponding hotel (e.g., Songting Hotel).  
9. If **d** is false, evaluate **condition e** (first visit).  
10. If **e** is true, select the corresponding hotel (e.g., Qinglan Hotel).  
11. If **e** is false, evaluate **condition f** (at least two people).  
12. If **f** is true, select the corresponding hotel (e.g., Yunbo Hotel).  
13. If all conditions are false, use the default hotel (e.g., Qinglan Hotel).  

## Verification  
- Confirm the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
