# Promotion Selection Order Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on the order's attributes, evaluating conditions in sequence and using the first true condition.

## Possible Strategies
1. Check if the customer is a member (b = true) and is the first true condition.
2. If not, check if the order was placed on Saturday or Sunday (f = true).
3. If not, check if the subtotal is at least CNY 200 (d = true).
4. If none of the conditions are true, apply the default "No promotion".

## Retrieved Lessons
- OD-od09-h07: Applies "Double points" when membership is true and is the first true condition.
- OD-od09-h18: Applies "CNY 20 off" when first order (a), app (c), and subtotal (d) are true and evaluated first.
- OD-od09-h19: Applies "Double points" when subtotal is at least CNY 200 (d), unless another condition is true first.

## Execution Checklist
1. **Check Membership Status (b):**  
   - If `b = true` and this condition is evaluated first, apply "Double points".
   - If `b = true` but another condition (a, c, d, e, f) is true first, use that condition's promotion.

2. **Check Order Day (f):**  
   - If `f = true` and no higher-priority condition is met, apply "CNY 20 off" if the subtotal (d) is also true.
   - If `f = true` but no higher-priority condition is met, apply "Free shipping" if the subtotal (d) is also true.

3. **Check Subtotal (d):**  
   - If `d = true` and no higher-priority condition is met, apply "Double points" if membership (b) is true.
   - If `d = true` and no higher-priority condition is met, apply "CNY 20 off" if first order (a), app (c), or store-brand item (e) is true.

4. **Default:**  
   - If none of the conditions are true, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order: membership (b) → order day (f) → subtotal (d).
- Verify attribute values against exact definitions (e.g., "Saturday/Sunday" for f, "CNY 200" for d).
- If multiple conditions are true, prioritize the first one in the sequence.
- The default "No promotion" applies only if all three conditions (b, f, d) are false.