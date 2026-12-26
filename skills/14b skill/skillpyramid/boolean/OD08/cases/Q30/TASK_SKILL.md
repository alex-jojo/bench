# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for a customer order using structured facts (a-f) and prioritized conditions. This task involves evaluating three ordered conditions in sequence and applying the first matching promotion, with a default fallback if no conditions are met.

## Possible Strategies
Evaluate the three prioritized conditions in sequence:
1. Check if the first condition (a: first order) is true
2. Check if the second condition (b AND c: member + app order) is true
3. Check if the third condition (e OR f: store-brand item or weekend order) is true
Apply the first true condition's associated promotion. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **promotion-condition-evaluation-framework**: Hierarchical promotion assignment system using six structured facts (a-f) with three prioritized conditions and a default fallback.
- **OD-od08-h12**: If an order includes a store-brand item (e) and/or was placed on a weekend (f), the promotion is "Free shipping" (but only if this condition is evaluated before other applicable conditions).
- **OD-od08-h01**: When an order is placed via the app (c) and includes a store-brand item (e), the promotion is "CNY 20 off".

## Execution Checklist
1. **Check Condition 1**: Is this the customer's first order (a)?  
   - In this case: `prior_completed_orders = 2` → a = **False**
2. **Check Condition 2**: Is the customer a member (b) AND placed the order through the app (c)?  
   - In this case: `membership_status = "Member"` (b = **True**), `order_channel = "App"` (c = **True**) → Condition 2 = **True**
3. **Check Condition 3**: Does the order include a store-brand item (e) OR was it placed on a weekend (f)?  
   - In this case: `product_brands = "Includes a store-brand item"` (e = **True**), `order_day = "Saturday"` (f = **True**) → Condition 3 = **True** (but Condition 2 was already true, so this is not evaluated)

**Promotion Mapping**:
- Condition 1 (a) → "Double points" (if true)
- Condition 2 (b AND c) → "CNY 20 off" (based on OD-od08-h01)
- Condition 3 (e OR f) → "Free shipping" (based on OD-od08-h12)
- Default → "No promotion"

Since Condition 2 is true, the promotion is **"CNY 20 off"**.

## Cautions
- Ensure conditions are evaluated in strict priority order (Condition 1 → 2 → 3).
- Default "No promotion" should only be used when all conditions are explicitly false.
- Verify that all six facts (a-f) are used exactly once across the three conditions (this is guaranteed by the task structure).
- If retrieved conditions conflict (e.g., different promotions for similar fact combinations), prioritize the most recent or specific evidence.

Current observations and environment feedback always override this skill.