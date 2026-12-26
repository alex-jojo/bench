# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct promotion label based on sequential evaluation of three fact-based conditions, with the first true condition overriding the default.

## Possible Strategies
Evaluate three conditions in order, using the six defined facts (a-f) without overlap. Apply the first true condition's promotion, or default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **OD-od04-h02**: If a (first order) and d (subtotal ≥ CNY 200) are true, apply "CNY 20 off".
- **OD-od04-h10**: If b (Member), c (App), and e (store-brand item) are true, apply "Double points".
- **ordered-condition-evaluation-for-promotion-assignment**: Conditions must be checked in a predefined order, with the first true condition determining the promotion.

## Execution Checklist
1. **Parse Order Facts**:
   - a: `prior_completed_orders = 0` → **True**
   - b: `membership_status = "Member"` → **True**
   - c: `order_channel = "App"` → **True**
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200` → **True (218)**
   - e: `product_brands = "Store-brand item"` → **False (Third-party brands only)**
   - f: `order_day = Saturday/Sunday` → **True**

2. **Evaluate Conditions in Order**:
   - **Condition 1**: `a AND d` (First order + subtotal ≥ 200) → **True** → Apply **"CNY 20 off"**
   - **Condition 2**: `b AND c` (Member + App) → **True**, but skipped since Condition 1 was true.
   - **Condition 3**: `e OR f` (Store-brand item or weekend) → **True**, but skipped since Condition 1 was true.

3. **Apply Promotion**:
   - The first true condition (`a AND d`) triggers **"CNY 20 off"**.

## Cautions
- The exact order of conditions is not explicitly defined in the task description.
- The six facts must be used exactly once across the three conditions (no overlap).
- If conditions are ordered differently (e.g., `b AND c` first), the result may change. This example assumes `a AND d` is the first condition based on OD-od04-h02's trajectory.

Current observations and environment feedback always override this skill.