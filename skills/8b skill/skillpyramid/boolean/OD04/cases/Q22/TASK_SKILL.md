# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition in a sequence of ordered conditions. If all conditions are false, apply the default promotion.

## Possible Strategies
Evaluate conditions in the following priority order:
1. Check if the order meets the first condition (app usage + store-brand item)
2. If not, check the second condition (weekend placement + subtotal threshold)
3. If not, check the third condition (first order or member status)
4. If all false, apply default promotion

## Retrieved Lessons
- Use app (c) and store-brand (e) combination for "Double points" promotion
- Prioritize app usage (c) for "Free shipping" promotion
- Consider weekend (f) and subtotal (d) for "CNY 20 off" promotion
- Evaluate first order (a) or member (b) status for "Double points" promotion

## Execution Checklist
1. Check if order was placed via app (c) and includes store-brand item (e):
   - If true → Apply "Double points" promotion
2. If above condition fails, check if order was placed on weekend (f) and subtotal ≥ CNY 200 (d):
   - If true → Apply "CNY 20 off" promotion
3. If above conditions fail, check if order is first (a) or customer is member (b):
   - If true → Apply "Double points" promotion
4. If all conditions fail, apply "No promotion" as default

## Cautions
- Conditions must be evaluated in strict order
- Subtotal thresholds require separate verification
- Membership status is negated by "Regular customer" designation
- Store-brand items (e) and app usage (c) are mutually exclusive in condition 1
- Weekend (f) and subtotal (d) are mutually exclusive in condition 2

Current observations and environment feedback always override this skill.