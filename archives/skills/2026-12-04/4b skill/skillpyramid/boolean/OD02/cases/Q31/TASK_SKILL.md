# Condition-Based Promotion Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct promotion based on order conditions: subtotal, store-brand items, weekend placement, and app usage.

## Possible Strategies
1. Check if subtotal meets condition d (≥CNY 200) → apply "CNY 20 off".
2. Check if order includes store-brand item (e) and placed on weekend (f) → apply "Double points".
3. Check if order placed via app (c) and includes store-brand item (e) → apply "Free shipping".
4. Default to "No promotion" if none apply.

## Retrieved Lessons
- **CNY 20 off**: Apply when subtotal ≥200 (OD-od02-h10).
- **Double points**: Apply when store-brand item + weekend (OD-od02-h11).
- **Free shipping**: Apply when app + store-brand item (OD-od02-h12).

## Execution Checklist
1. Check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 → "CNY 20 off".
2. Check if `product_brands` includes store-brand item and `order_day` is Saturday/Sunday → "Double points".
3. Check if `order_channel` is "App" and `product_brands` includes store-brand item → "Free shipping".
4. If none apply, select "No promotion".

## Cautions
- Order of condition evaluation is critical.
- Each fact (a-f) must be used exactly once across conditions.
- Environment feedback always overrides this skill.