# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label (Double points, CNY 20 off, Free shipping, or No promotion) by evaluating three ordered conditions using the six order facts (a-f).

## Possible Strategies
Evaluate conditions in priority order using patterns from historical cases:
1. Check if merchandise subtotal ≥ CNY 200 **and** includes store-brand item (d AND e) → "CNY 20 off"
2. Check if order was placed on weekend (f) → "Free shipping"
3. Check if first order **and** member status (a AND b) → "Double points"
Default to "No promotion" if none apply.

## Retrieved Lessons
- From OD-od03-h20: When d (subtotal ≥ 200) and e (store-brand item) are both true, "CNY 20 off" applies, overriding weekend-based promotions.
- From OD-od03-h13: Conditions like "app + subtotal ≥ 200" map to "Free shipping", but this case uses "Website" channel.
- From promotion-application-logic: Conditions must be evaluated in priority order, with each fact used exactly once across conditions.

## Execution Checklist
1. Parse order facts:
   - a: prior_completed_orders = 0 → TRUE
   - b: membership_status = "Member" → TRUE
   - c: order_channel = "Website" → FALSE
   - d: merchandise_subtotal ≥ 200 → TRUE (218)
   - e: includes store-brand item → TRUE
   - f: order_day = "Saturday" → TRUE

2. Evaluate conditions in priority order:
   - Condition 1: d AND e → TRUE → Apply "CNY 20 off"
   - (No need to evaluate other conditions as first condition is met)

## Cautions
- Conditions are environment-specific and not explicitly defined; must infer from fact patterns and historical skill mappings.
- Default is only used when all conditions are false.
- Multiple facts may be true but only the first condition is applied.

Current observations and environment feedback always override this skill.