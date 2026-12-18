# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions and default rules for an order.

## Possible Strategies
Evaluate the three ordered conditions in sequence:
1. Check if the customer has no prior orders (a)
2. Verify membership status (b) and app order channel (c)
3. Confirm subtotal threshold (d) and store-brand item (e)

If all conditions are false, apply the default promotion "No promotion".

## Retrieved Lessons
- When a customer is a member (b) and the subtotal meets the CNY 200 threshold (d), apply "Double points" promotion.
- Evaluate conditions in strict order: first-time orders (a), member status (b) and app channel (c), then subtotal (d) and store-brand items (e).

## Execution Checklist
1. **Check first-time order (a)**: 
   - The customer has 2 prior orders → a = false
2. **Check member status (b) and app order (c)**: 
   - Membership status is "Member" (b = true) and order was placed through the app (c = true)
3. **Check subtotal (d) and store-brand item (e)**: 
   - Subtotal is CNY 218 (d = true) and order includes third-party brands only (e = false)

**Decision**: Since condition 2 (b AND c) is true, apply "Double points" promotion. Subtotal threshold (d) is also true but secondary to condition 2.

## Cautions
- Ensure conditions are evaluated in exact order.
- The default "No promotion" applies only if all three conditions are false.
- Subtotal threshold must be verified using the check-subtotal-threshold skill when applicable.