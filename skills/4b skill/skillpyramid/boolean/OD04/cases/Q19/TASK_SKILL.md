# Promotion Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order attributes and condition evaluation.

## Possible Strategies
Evaluate conditions in order of priority, using the first true condition. Check for first-order status, membership, app usage, subtotal, store-brand items, and weekend placement.

## Retrieved Lessons
- OD-od04-h12: Applies "Double points" when the customer's first order (a) is true.
- OD-od04-h07: Applies "Free shipping" when the order includes a store-brand item (e) and is placed on Saturday (f).
- OD-od04-h11: Applies "Free shipping" when the order includes a store-brand item (e) and was placed on a weekend (f).

## Execution Checklist
1. Check if the customer's first order status (a) is true. If true, apply "Double points".
2. If a is false, check if the order includes a store-brand item (e) and is placed on Saturday (f). If true, apply "Free shipping".
3. If none of the above conditions are met, check if the subtotal meets the threshold (d) and the order is placed on a weekend (f). If true, apply "CNY 20 off".
4. If all conditions fail, apply "No promotion".

## Cautions
- Ensure each fact is used exactly once across conditions.
- Prioritize condition order as specified.
- Current observations and environment feedback always override this skill.