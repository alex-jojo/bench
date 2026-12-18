# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition checks using order metadata.

## Possible Strategies
Evaluate conditions in the specified order, prioritizing membership status and app usage. Use the first true condition to determine the promotion.

## Retrieved Lessons
- Use condition-evaluation-in-order to check facts a-f in sequence.
- Membership (b) and app (c) conditions often trigger "CNY 20 off" or "Double points".
- Store-brand (e) and weekend (f) conditions trigger "Free shipping" if met.

## Execution Checklist
1. Check if the order meets condition a (first order) → "Double points"
2. Check if the order meets condition b (membership) → "CNY 20 off"
3. Check if the order meets condition d (subtotal ≥200) → "CNY 20 off"
4. If all conditions fail, default to "No promotion"

## Cautions
- Conditions must be evaluated in strict order.
- Membership (b) and app (c) conditions override other promotions.
- Store-brand (e) and weekend (f) conditions only trigger "Free shipping" if both are true.

Current observations and environment feedback always override this skill.