# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate sequential conditions based on order attributes to select the correct promotion from four options.

## Possible Strategies
1. Parse order attributes into boolean facts (a-f)
2. Construct three conditions using the facts
3. Evaluate conditions in sequence
4. Select the first true condition or default

## Retrieved Lessons
- **sequential-promotion-evaluation**: Provides abstract pattern for sequential promotion evaluation
- **OD-od01-h13**: Demonstrates how app usage (c) and subtotal (d) can trigger "CNY 20 off"
- **OD-od01-h16**: Shows that first-order (a) and weekend (f) combination can trigger "CNY 20 off"
- **OD-od01-h12**: Highlights that store-brand items (e) can trigger promotions when combined with other facts
- **OD-od01-h17**: Confirms membership (b) and subtotal (d) combination for "CNY 20 off"
- **OD-od01-h01**: Demonstrates prioritization of conditions like e AND f for "Free shipping"

## Execution Checklist
1. **Parse Facts**:
   - a: prior_completed_orders = 0 → TRUE
   - b: membership_status = "Member" → TRUE
   - c: order_channel = "App" → TRUE
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping = 86 → FALSE
   - e: product_brands = "Includes a store-brand item" → TRUE
   - f: order_day = "Wednesday" → FALSE

2. **Evaluate Conditions in Sequence**:
   - **Condition 1**: e (store-brand item) AND f (weekend) → FALSE (f is Wednesday)
   - **Condition 2**: b (Member) AND d (subtotal ≥200) → FALSE (d is 86)
   - **Condition 3**: a (first order) AND c (app) → TRUE

3. **Select Promotion**:
   - Condition 3 (a AND c) is the first true condition → Apply "Double points"

4. **Default**:
   - If all conditions are false, apply "No promotion"

## Cautions
- Must ensure each fact is used exactly once across conditions
- Must follow strict evaluation order of conditions
- Default promotion should only be applied when all conditions fail
- The exact mapping of conditions to promotions depends on the store's specific rule set

Current observations and environment feedback always override this skill.