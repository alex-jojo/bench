---
name: Promotion Decision Logic Based on Condition Priority
description: |
  A high-level pattern for evaluating promotions based on sequential condition checks, ensuring each of the six facts (a, b, c, d, e, f) is used exactly once across conditions.
---

# Promotion Decision Logic Based on Condition Priority  

## Purpose  
Applies promotions by evaluating conditions in a prioritized order, using each fact exactly once, and defaults to "No promotion" if none apply.  

## When to Use  
- Sequential condition checks: (b AND e) > (e AND f) > (d AND f) > (a)  
- Each of the six facts (a, b, c, d, e, f) must be used exactly once across conditions.  

## Inputs / Expected Context  
- Customer's first order status (a)  
- Membership status (b)  
- App order (c)  
- Subtotal ≥ 200 (d)  
- Store-brand item (e)  
- Weekend (f)  

## Workflow  
1. Check (b AND e) → "CNY 20 off" if true.  
2. If not, check (e AND f) → "CNY 20 off" if true.  
3. If not, check (d AND f) → "CNY 20 off" if true.  
4. If not, check (a) → "CNY 20 off" if true.  
5. If none apply, default to "No promotion".  

## Verification  
- Confirm conditions are evaluated in order of priority (b&e > e&f > d&f > a).  
- Validate all six facts are used exactly once across conditions.  
- Ensure "CNY 20 off" is the only promotion applicable to these conditions.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order.  
- Facts must be used exactly once across all conditions.  
- "CNY 20 off" is the only promotion applicable to these conditions.  
- Default applies only when none of the conditions are met.  

## Output  
"CNY 20 off" promotion applied when any of the four conditions are true; otherwise "No promotion".
