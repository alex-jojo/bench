# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion to apply based on six unique order facts (a-f) and three ordered conditions, using the first true condition or default if none match.

## Possible Strategies
Evaluate conditions in predefined order using unique fact assignments. Check for the first true condition among:
1. Store-brand item AND weekend order (e AND f) → "Free shipping"
2. First order AND member status (a AND b) → "Double points"
3. App channel AND subtotal ≥ CNY 200 (c AND d) → "CNY 20 off"

## Retrieved Lessons
- **promotion-evaluation-logic**: Sequential condition evaluation with unique fact assignment ensures all six facts are used exactly once across conditions.
- **OD-od07-h03**: When store-brand item (e) and weekend order (f) are true, "Free shipping" applies if evaluated before other conditions.
- **OD-od07-h18**: Member (b) AND subtotal ≥ 200 (d) triggers "Free shipping" in some cases, but this condition must be evaluated after e AND f to avoid conflict.

## Execution Checklist
1. Map order data to boolean facts:
   - a: prior_completed_orders = 0 → TRUE
   - b: membership_status = "Member" → TRUE
   - c: order_channel = "App" → TRUE
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 → TRUE
   - e: product_brands = "Includes a store-brand item" → TRUE
   - f: order_day = "Saturday" → TRUE

2. Evaluate conditions in order:
   - **Condition 1**: e AND f → TRUE → Apply "Free shipping"
   - **Condition 2**: a AND b → TRUE (but Condition 1 already triggered)
   - **Condition 3**: c AND d → TRUE (but Condition 1 already triggered)

3. Apply the first true condition: "Free shipping"

## Cautions
- Ensure all six facts are uniquely assigned across conditions (e.g., e AND f in Condition 1, a AND b in Condition 2, c AND d in Condition 3).
- Environment feedback may override condition assumptions (e.g., if Condition 1 is not the correct order).
- Default promotion ("No promotion") applies only when all conditions are false.

Current observations and environment feedback always override this skill.