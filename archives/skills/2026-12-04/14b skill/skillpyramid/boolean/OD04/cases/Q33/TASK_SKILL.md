# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based promotion selection based on order attributes and sequential condition evaluation.

## Possible Strategies
Evaluate three conditions in sequence using order facts, applying the first true condition or default if none apply. Conditions are structured combinations of the six facts (a-f).

## Retrieved Lessons
- **ordered-condition-evaluation-for-promotion-assignment**: Sequential evaluation of three conditions with the first true condition overriding the default.
- **OD-od04-h05**: Promotion logic may prioritize different fact combinations, but conditions requiring membership (b) or first-order status (a) are excluded if those facts are false.
- **OD-od04-h18**: If none of the three conditions are satisfied, the default "No promotion" applies.

## Execution Checklist
1. **Parse order facts**:
   - a = prior_completed_orders = 0? (False, as 2 orders exist)
   - b = membership_status = "Member"? (False, "Regular customer")
   - c = order_channel = "App"? (False, "Website")
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200? (True, 218)
   - e = product_brands include store-brand? (False, "Third-party brands only")
   - f = order_day = Saturday/Sunday? (False, Wednesday)

2. **Evaluate conditions in priority order**:
   - **Condition 1**: a AND d → "CNY 20 off"? (False, a is false)
   - **Condition 2**: e OR f → "Free shipping"? (False, e and f are false)
   - **Condition 3**: b AND c → "Double points"? (False, b and c are false)

3. **Apply default**: If all conditions are false, use "No promotion".

## Cautions
- Conditions must be evaluated in strict sequence as defined by the task.
- Fact mappings (e.g., which facts compose each condition) must align with the task structure.
- The exact conditions are not explicitly provided, so inferred logic based on retrieved examples is used.
- If environment feedback contradicts this logic, adapt to the new information.

Current observations and environment feedback always override this skill.