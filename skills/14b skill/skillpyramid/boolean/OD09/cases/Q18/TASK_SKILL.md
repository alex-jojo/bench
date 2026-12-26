# Promotion Assignment via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Promotion Assignment: Select the correct promotion label based on structured order facts and ordered condition checks.

## Possible Strategies
Evaluate three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- From **OD-od09-h03**: Membership status and order channel facts influence promotion eligibility, with "CNY 20 off" requiring subtotal ≥ CNY 200.
- From **OD-od09-h14**: "CNY 20 off" is triggered when membership status (b) and subtotal (d) are both true.
- From **OD-od09-h15**: "Double points" is triggered when first order (a), app channel (c), and store-brand item (e) are all true.

## Execution Checklist
1. **Parse order facts**:
   - a: `prior_completed_orders` = 0 → **True**
   - b: `membership_status` = "Member" → **True**
   - c: `order_channel` = "App" → **True**
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 → **False** (86 < 200)
   - e: `product_brands` = "Includes a store-brand item" → **True**
   - f: `order_day` = "Saturday" or "Sunday" → **False** (Wednesday)

2. **Evaluate conditions in sequence**:
   - **Condition 1**: Likely `a AND c AND e` (first order + app + store-brand item) → **True** (from OD-od09-h15)
   - **Condition 2**: Likely `b AND d` (member + subtotal ≥ 200) → **False** (d is false)
   - **Condition 3**: Likely `f` (weekend order) → **False** (Wednesday)

3. **Map first true condition to promotion**:
   - Condition 1 (`a AND c AND e`) → **"Double points"** (as observed in OD-od09-h15)

4. **Default fallback**: If all conditions fail, apply **"No promotion"**.

## Cautions
- Ensure each of the six facts is used exactly once across conditions.
- The order of condition evaluation is critical for correct promotion assignment.
- Default promotion should only be applied when all conditions are false.
- Avoid assuming promotions based on untested fact combinations (e.g., `e AND f` without `b`).

Current observations and environment feedback always override this skill.