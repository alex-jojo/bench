# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if the customer is a first-time orderer (a). If true, apply "Double points".
2. Check if the customer is a member (b). If true, apply "Double points".
3. Check if the order was placed via app (c) and subtotal ≥ CNY 200 (d). If true, apply "CNY 20 off".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- "Double points" applies to first-time orders or subtotal ≥ CNY 200 (OD-od04-h14).
- "No promotion" is the default when none of the conditions are met (OD-od04-h16).
- "Double points" also applies to first-time orders placed on Saturday (OD-od04-h18).

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a): false.
- Check if `membership_status` is "Member" (b): false.
- Check if `order_channel` is "App" (c) and `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d): true.
- Apply "CNY 20 off" as the first true condition.

## Cautions
- Always evaluate conditions in strict order. Do not skip or re-evaluate conditions.
- Verify that all six facts are correctly applied to the conditions.
- Current observations and environment feedback always override this skill.