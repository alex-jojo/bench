# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using customer order facts (a-f) to select the first matching promotion, defaulting to no promotion if none match

## Possible Strategies
Evaluate conditions in sequence using the following logic:
1. Check if order includes store-brand item (e) and was placed through app (c)
2. Check if merchandise subtotal meets CNY 200 threshold (d) and order placed on weekend (f)
3. Check if first order (a) with member status (b) placed through app (c)

## Retrieved Lessons
- od-od02-h17: Store-brand item (e) and app order (c) trigger "Free shipping"
- od-od02-h10: First order (a) with CNY 200+ subtotal (d) triggers "CNY 20 off"
- od-od02-h02: Member (b) and app order (c) trigger "Free shipping"

## Execution Checklist
1. Parse order facts:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal >= 200 (false, 86 CNY)
   - e = product_brands includes store-brand (true)
   - f = order_day is Saturday/Sunday (false, Wednesday)

2. Evaluate conditions in order:
   - Condition 1: c AND e → true (App + store-brand item)
   - Condition 2: d AND f → false (86 < 200 and Wednesday)
   - Condition 3: a AND b AND c → true (first order, Member, App)

3. Apply first true condition:
   - Condition 1 matches "Free shipping" promotion

## Cautions
- Conditions must be evaluated in strict order
- Each fact (a-f) is used exactly once across conditions
- Default to "No promotion" only if all conditions are false
- Ensure no conflicting promotions are applied simultaneously

Current observations and environment feedback always override this skill.