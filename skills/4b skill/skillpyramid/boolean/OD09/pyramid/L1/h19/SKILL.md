---
name: OD-od09-h19
description: |
  Applies "Double points" promotion when the merchandise subtotal meets the CNY 200 threshold (condition d).
---

# Double Points for Subtotal Threshold

## Purpose  
Identify and apply the "Double points" promotion when the merchandise subtotal meets the CNY 200 threshold.

## When to Use  
- Merchandise subtotal ≥ CNY 200 (condition d = true)  
- No other conditions are prioritized over this threshold-based rule.

## Inputs / Expected Context  
- `d`: Merchandise subtotal (true if ≥ CNY 200)  
- Other facts (a, b, c, e, f) are irrelevant for this condition.  

## Workflow  
1. Check if `d` (merchandise subtotal ≥ CNY 200) is true.  
2. If true, apply "Double points" promotion.  
3. If false, defer to subsequent conditions.  

## Verification  
- Confirm that `d` is true in the order context.  
- Ensure no higher-priority conditions (e.g., first-order or app-based rules) override this rule.  

## Constraints / Guardrails  
- Only applicable when `d` is true.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `d`.  

## Output  
"Double points" promotion applied when the merchandise subtotal meets the CNY 200 threshold.

[reuse skill: double-points-first-order-app | when: a and c | provides: Double points]
