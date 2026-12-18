# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions to determine the applicable promotion, using a default fallback if no conditions are met.

## Possible Strategies
1. **Identify True Facts**: Check which of the six facts (a, b, c, d, e, f) are true based on the order details.
2. **Evaluate Conditions in Order**: 
   - **Condition 1**: (a OR b) → "Double points"
   - **Condition 2**: (c OR d) → "CNY 20 off"
   - **Condition 3**: (e OR f) → "Free shipping"
3. **Apply Default**: If all conditions are false, use "No promotion".

## Retrieved Lessons
- **Condition Structure**: Conditions use OR logic, with each fact used exactly once across the three conditions.
- **Priority Order**: Conditions are evaluated sequentially; the first true condition determines the promotion.
- **Default Fallback**: "No promotion" applies only if all conditions are explicitly false.

## Execution Checklist
1. **Check Facts**:
   - **a (First Order)**: `prior_completed_orders == 0` → **True**
   - **b (Member)**: `membership_status == "Member"` → **True**
   - **c (App Order)**: `order_channel == "App"` → **False** (Website)
   - **d (Subtotal ≥200)**: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → **False** (86 < 200)
   - **e (Store-Brand Item)**: `product_brands == "Includes a store-brand item"` → **True**
   - **f (Weekend)**: `order_day == "Saturday"` → **True**

2. **Evaluate Conditions**:
   - **Condition 1**: (a OR b) → **True** (a and b are true). Apply **"Double points"**.
   - **Condition 2**: (c OR d) → **False** (c and d are false).
   - **Condition 3**: (e OR f) → **True** (e and f are true). However, Condition 1 already triggered a promotion.

3. **Select Promotion**:
   - The first true condition (Condition 1) determines the promotion: **"Double points"**.

## Cautions
- **Condition Priority**: Ensure conditions are evaluated in the specified order. Earlier conditions override later ones.
- **Fact Usage**: Each fact is used exactly once across conditions. No reuse of facts in multiple conditions.
- **Default Applicability**: "No promotion" is only valid if all conditions are explicitly false, which is not the case here.

Current observations and environment feedback always override this skill.