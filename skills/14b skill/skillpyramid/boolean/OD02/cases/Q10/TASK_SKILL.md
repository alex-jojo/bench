# Promotion Selection Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label from "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the order's six facts (a-f) and three ordered conditions.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f), prioritizing conditions that check for store-brand items (e), membership status (b), and subtotal thresholds (d), with fallback to default promotion.

## Retrieved Lessons
- od-od02-h17: Check for store-brand item (e) to apply "Free shipping" promotion
- od-od02-h02: Consider membership status (b) and order channel (c) for "Free shipping"
- od-od02-h10: Validate first-order (a) and subtotal (d) for "CNY 20 off"

## Execution Checklist
1. Evaluate conditions in order using the six facts:
   - Condition 1: Check if (e) store-brand item is present
   - Condition 2: Check if (d AND f) merchandise subtotal ≥ CNY 200 AND order on weekend
   - Condition 3: Check if (a AND b AND c) first order, member, and app channel
2. Apply the first true condition's corresponding promotion
3. If all conditions are false, apply default "No promotion"

## Cautions
- Order channel (website vs app) affects promotion eligibility
- Subtotal threshold (CNY 200) is critical for some promotions
- Order day (Saturday/Sunday) may influence condition evaluation

Current observations and environment feedback always override this skill.