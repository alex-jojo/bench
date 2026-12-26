# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label for an order based on six predefined facts and three ordered conditions

## Possible Strategies
Evaluate conditions in sequence using the six facts (a-f) to determine the first true condition. Map the first true condition to its associated promotion label. Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- From OD-od10-h15: First-time orders (a=true) with subtotal ≥ CNY 200 (d=true) trigger "Double points" even if other facts are false
- From OD-od10-h03: Store-brand items (e=true) combined with subtotal ≥ CNY 200 (d=true) trigger "CNY 20 off"
- From OD-od10-h06: When conditions fail to meet, default to "No promotion" even if some facts are true

## Execution Checklist
1. Parse order data to extract facts:
   - a: prior_completed_orders == 0 (true)
   - b: membership_status == "Member" (true)
   - c: order_channel == "App" (true)
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (true)
   - e: product_brands contains "store-brand" (false)
   - f: order_day is Saturday/Sunday (true)

2. Evaluate conditions in sequence:
   - Condition 1: a AND d → "Double points" (true)
   - Condition 2: e AND d → "CNY 20 off" (false)
   - Condition 3: c AND f → "Free shipping" (true but not evaluated)

3. Select first true condition:
   - Condition 1 is true, so apply "Double points"

## Cautions
- Ensure each fact is used exactly once across conditions
- Maintain strict evaluation order of conditions
- Default to "No promotion" only when all conditions fail
- Do not assume condition order if not explicitly defined

Current observations and environment feedback always override this skill.