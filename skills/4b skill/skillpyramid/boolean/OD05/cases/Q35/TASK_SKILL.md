# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if the order meets any of the three prioritized conditions (a, f, d) in sequence.
2. If a condition is true, apply the corresponding promotion.
3. If none of the conditions are true, default to "No promotion".

## Retrieved Lessons
- Weekend orders (f) prioritize "Free shipping" when applicable.
- Subtotal ≥ 200 (d) and store-brand items (e) trigger "CNY 20 off".
- Membership (b) and app placement (c) trigger "Double points".

## Execution Checklist
1. Check if the order is a first order (a): False (prior orders = 2).
2. Check if the order is on weekend (f): True (Saturday).
3. Check if subtotal ≥ 200 (d): False (subtotal = 86).
4. Check if order includes store-brand item (e): False (third-party brands only).
5. Since condition f is true, apply "Free shipping".

## Cautions
- Weekend promotions (f) override other conditions if applicable.
- Ensure all conditions are evaluated in order of priority.
- Default to "No promotion" only when none of the conditions are met.