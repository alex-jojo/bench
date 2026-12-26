# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order attributes and condition evaluation priority.

## Possible Strategies
Evaluate conditions in priority order (d > e > f > a > b > c). Check if any conditions are met and apply the corresponding promotion.

## Retrieved Lessons
- Use condition-evaluation-order to strictly follow d > e > f > a > b > c priority
- Store-brand item (e) triggers "Free shipping" if no higher-priority conditions are met
- App channel (c) only triggers "Double points" if it's the first true condition after evaluating d > e > f

## Execution Checklist
1. Check if d (subtotal ≥ CNY 200) is true - **False** (86 < 200)
2. Check if e (store-brand item) is true - **True** (Includes a store-brand item)
3. Since e is true and no higher-priority conditions are met, apply "Free shipping"
4. Verify no conflicting conditions (f, a, b, c) override this result

## Cautions
- Ensure condition evaluation order strictly follows d > e > f > a > b > c
- Store-brand item (e) takes precedence over app channel (c) in this priority sequence
- No promotion is applied only if all conditions are false

Current observations and environment feedback always override this skill.