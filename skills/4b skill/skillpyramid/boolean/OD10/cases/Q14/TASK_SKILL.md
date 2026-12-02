# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for an order based on six key facts: first order status, membership, order channel, subtotal, store-brand item, and order day.

## Possible Strategies
1. Check if the order is a first order (a) or placed via app (c). 
2. Verify membership status (b) and subtotal (d) for potential "CNY 20 off".
3. Confirm subtotal (d), store-brand item (e), and weekend (f) for "Free shipping".
4. Default to "No promotion" if none of the conditions are met.

## Retrieved Lessons
- "CNY 20 off" applies when membership (b) and subtotal (d) are both true.
- "Free shipping" requires subtotal (d), store-brand item (e), and weekend (f).
- Conditions are evaluated in strict order, not based on fact overlaps.

## Execution Checklist
Check if any of the following conditions are true:
1. First order (a) → "Double points"
2. Membership (b) AND subtotal (d) ≥ 200 CNY → "CNY 20 off"
3. Subtotal (d) ≥ 200 CNY AND store-brand item (e) AND weekend (f) → "Free shipping"
If none are true, apply "No promotion".

## Cautions
- Conditions are evaluated in strict sequence. Early conditions override later ones.
- Ensure the order day (f) is checked for weekend status.
- Fact reuse is not allowed across conditions.
Current observations and environment feedback always override this skill.