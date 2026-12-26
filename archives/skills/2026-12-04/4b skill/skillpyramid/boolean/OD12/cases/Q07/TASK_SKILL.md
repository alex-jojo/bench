# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if the customer is a first-order (a) → "Double points".
2. If not, check if the order includes a store-brand item (e) or is placed on a weekend (f) → "CNY 20 off".
3. If not, check if the subtotal is ≥200 (d) → "Free shipping".
4. Default to "No promotion" if none apply.

## Retrieved Lessons
- If the customer is a first-order (a), apply "Double points".
- If the order includes a store-brand item (e) or is placed on a weekend (f), apply "CNY 20 off".
- If the subtotal is ≥200 (d), apply "Free shipping".
- Use the first true condition in order; if none apply, default to "No promotion".

## Execution Checklist
- Check if a (first order) is true. If yes, apply "Double points".
- Else, check if e (store-brand item) is true. If yes, apply "CNY 20 off".
- Else, check if f (Saturday/Sunday) is true. If yes, apply "CNY 20 off".
- Else, check if d (subtotal ≥200) is true. If yes, apply "Free shipping".
- Else, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in order. Verify that each fact is used exactly once across conditions.
- Current observations and environment feedback always override this skill.