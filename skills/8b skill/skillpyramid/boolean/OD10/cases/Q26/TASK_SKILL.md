# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating conditions in sequence and applying the first true condition's promotion, defaulting to "No promotion" when all conditions fail.

## Possible Strategies
1. Check if the order includes a store-brand item (e) and meets the subtotal threshold (d)
2. If false, check if the order was placed via app (c) on a weekend (f)
3. If false, check if the customer is a member (b) or placed a first order (a)
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Use store-brand (e) + subtotal (d) as primary condition for "CNY 20 off" promotion
- Default to "No promotion" when app (c) conditions fail without meeting subtotal/store-brand
- Prioritize weekend (f) as secondary condition when other checks fail
- Ensure conditions are evaluated in exact order with distinct facts

## Execution Checklist
- Check if (d AND e) → apply "CNY 20 off"
- If false, check if (c AND f) → apply "Free shipping"
- If false, check if (b OR a) → apply "Double points"
- If all conditions fail, default to "No promotion"

## Cautions
- Conditions must be evaluated in exact order
- Ensure correct mapping between conditions and labels
- Default only applies when all three conditions are false
- Verify that each condition uses distinct facts

Current observations and environment feedback always override this skill.