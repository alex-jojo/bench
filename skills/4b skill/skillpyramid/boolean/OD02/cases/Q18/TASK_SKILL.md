# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes and condition evaluation order.

## Possible Strategies
1. **Check Condition a (First Order):** If the customer has zero prior completed orders, apply "Double points".
2. **Check Condition e (Store-Brand Item):** If the order includes a store-brand item, apply "CNY 20 off".
3. **Check Condition f (Weekend):** If the order is placed on Saturday or Sunday, apply "Free shipping".
4. **Default:** If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od02-h13:** First-order status (a) directly maps to "Double points".
- **OD-od02-h14:** Store-brand item (e) triggers "CNY 20 off" if conditions are evaluated in order.
- **OD-od02-h11:** Store-brand item (e) and weekend (f) can conflict, but "Double points" takes precedence if a is true.
- **OD-od02-h08:** Default applies when none of the conditions are met.

## Execution Checklist
1. **Check if the order is a first order (a):** 
   - If true, apply **"Double points"**.
   - If false, proceed to next condition.
2. **Check if the order includes a store-brand item (e):**
   - If true, apply **"CNY 20 off"**.
   - If false, proceed to next condition.
3. **Check if the order was placed on a weekend (f):**
   - If true, apply **"Free shipping"**.
   - If false, apply **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in the correct order (a → e → f).
- Verify that each fact is used exactly once across the three conditions.
- Current observations and environment feedback always override this skill.