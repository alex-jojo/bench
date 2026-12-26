# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on structured order facts and condition evaluation.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f), selecting the first true condition. If all are false, apply the default promotion.

## Retrieved Lessons
- **OD-od06-h16**: When `b` (Member) and `e` (store-brand item) are true, "CNY 20 off" applies, not "Double points".
- **OD-od06-h15**: If `f` (weekend order) is true, "Free shipping" applies first, overriding other promotions.
- **OD-od06-h06**: If `a` (first order), `b` (Member), and `e` (store-brand item) are all true, "Double points" applies.
- **OD-od06-h13**: When `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are true, "CNY 20 off" applies.
- **OD-od06-h07**: If `c` (App) and `d` (subtotal ≥ CNY 200) are true, "Free shipping" applies.
- **OD-od06-h20**: If `c` (App) and `e` (store-brand item) are true, "Free shipping" applies.

## Execution Checklist
1. **Parse order data** into the six structured facts:
   - `a`: prior_completed_orders == 0
   - `b`: membership_status == "Member"
   - `c`: order_channel == "App"
   - `d`: merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200
   - `e`: product_brands == "Includes a store-brand item"
   - `f`: order_day is Saturday or Sunday

2. **Evaluate conditions in order**:
   - **Condition 1**: `a` AND `b` AND `e` → "Double points"
   - **Condition 2**: `c` AND `d` → "Free shipping"
   - **Condition 3**: `e` AND `f` → "CNY 20 off"

3. **Select the first true condition**:
   - If Condition 1 is true, apply "Double points".
   - If Condition 2 is true, apply "Free shipping".
   - If Condition 3 is true, apply "CNY 20 off".
   - If all are false, apply "No promotion".

## Cautions
- Ensure each fact is used exactly once across conditions.
- Prioritize the order of conditions strictly as defined.
- If `f` (weekend) is true, it may override other promotions depending on the condition order.
- Verify that `d` (subtotal) is correctly evaluated before applying promotions dependent on it.
- Avoid assuming condition order based on single instances; use the most consistent pattern from retrieved skills.

Current observations and environment feedback always override this skill.