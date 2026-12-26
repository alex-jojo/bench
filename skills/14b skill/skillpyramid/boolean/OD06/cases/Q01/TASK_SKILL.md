# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on six order facts and three ordered logical conditions.

## Possible Strategies
Evaluate three ordered logical conditions using the six facts (a-f), selecting the first true condition. If none apply, use the default "No promotion". The order of conditions is critical for correct promotion selection.

## Retrieved Lessons
- From **OD-od06-h15**: If the first condition checks `f` (weekend order), "Free shipping" applies immediately. Feedback confirms this takes priority over other conditions.
- From **OD-od06-h16**: When `b` (member) and `e` (store-brand) are true, "CNY 20 off" applies, but `e` is false in this case.
- From **OD-od06-h13**: When `d` (subtotal ≥200) and `e` (store-brand) are true, "CNY 20 off" applies, but `e` is false here.
- From **promotion-condition-evaluation**: The order of conditions determines promotion selection. Each fact is used exactly once across conditions.

## Execution Checklist
1. **Parse order facts**:
   - `a`: true (prior_completed_orders = 0)
   - `b`: true (membership_status = "Member")
   - `c`: false (order_channel = "Website")
   - `d`: true (merchandise_subtotal_cny = 218 ≥ 200)
   - `e`: false (product_brands = "Third-party brands only")
   - `f`: true (order_day = "Saturday")

2. **Evaluate conditions in order**:
   - **Condition 1**: Check if `f` (weekend order) is true → **"Free shipping"** applies (from OD-od06-h15).
   - **Condition 2**: If Condition 1 is false, check if `d` and `e` are true → `e` is false, so this condition fails.
   - **Condition 3**: If Conditions 1 and 2 are false, check if `a` and `b` are true → `a` and `b` are true, but the associated promotion is **not explicitly defined** in retrieved skills.

3. **Default**: If all conditions fail, apply **"No promotion"**.

## Cautions
- The exact mapping between conditions and promotions is partially unknown. Prioritize conditions with explicit feedback (e.g., `f` → "Free shipping").
- If `f` is the first condition, "Free shipping" overrides other promotions.
- Avoid assuming condition order unless explicitly supported by feedback (e.g., OD-od06-h15 confirms `f` is first).

Current observations and environment feedback always override this skill.