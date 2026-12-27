# Promotion Determination for Store

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order attributes and prioritized conditions.

## Possible Strategies
1. Check if the order was placed on a weekend (f = true). If true, apply "Free shipping".
2. If not a weekend order, check if the order meets conditions d (subtotal ≥ CNY 200) and e (store-brand item). If both are true, apply "CNY 20 off".
3. If neither condition applies, check if the customer is a Member (b = true) and placed via app (c = true). If true, apply "Double points".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od05-h08**: Apply "Free shipping" when order is placed on Saturday/Sunday (f = true).
- **OD-od05-h14**: Apply "CNY 20 off" when subtotal ≥ CNY 200 (d = true) and includes store-brand item (e = true), but only if not a weekend order.
- **OD-od05-h17**: Apply "Double points" when customer is a Member (b = true) and placed via app (c = true), unless order is on weekend (f = true).

## Execution Checklist
1. **Check order day (f)**: 
   - If order_day is "Saturday" or "Sunday" (f = true), apply **"Free shipping"**.
2. **Check subtotal and store-brand item (d & e)**: 
   - If merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (d = true) and product_brands includes store-brand item (e = true), apply **"CNY 20 off"**.
3. **Check membership and app usage (b & c)**: 
   - If membership_status is "Member" (b = true) and order_channel is "App" (c = true), apply **"Double points"**.
4. **Default**: If none of the above conditions are met, apply **"No promotion"**.

## Cautions
- **Priority**: Weekend orders (f = true) take precedence over other conditions.
- **Condition Order**: Evaluate conditions in strict sequence (f → d & e → b & c).
- **Fact Usage**: Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.
- **Conflicts**: "Free shipping" overrides other promotions when f = true.
- **Subtotal Check**: Subtotal must be ≥ CNY 200 (d = true) for "CNY 20 off".
- **Store-brand Item**: Order must include a store-brand item (e = true) for "CNY 20 off".

Current observations and environment feedback always override this skill.