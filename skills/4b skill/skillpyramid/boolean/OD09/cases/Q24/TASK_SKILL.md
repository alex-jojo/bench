# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify and apply the correct promotion based on order conditions and facts.

## Possible Strategies
Evaluate three conditions in order. If any condition is true, apply the corresponding promotion. Otherwise, use the default. The conditions are:
1. Check if (a and c) is true → "Double points"
2. Check if (d and e) is true → "CNY 20 off"
3. Check if (b and f) is true → "Free shipping"
Default: "No promotion"

## Retrieved Lessons
- OD-od09-h10: Check (a and c) first, then (d), then (e), then default.
- OD-od09-h13: Apply "CNY 20 off" when e (store-brand) is true and f (Saturday) is true.
- OD-od09-h01: Apply "Free shipping" when f (Saturday) is true after checking higher-priority conditions.

## Execution Checklist
1. Check if (a and c) is true:
   - a = false (prior orders = 2)
   - c = false (order channel = Website)
   - Result: false
2. Check if (d and e) is true:
   - d = false (subtotal = 86)
   - e = false (product brands = Third-party brands only)
   - Result: false
3. Check if (b and f) is true:
   - b = true (membership status = Member)
   - f = true (order day = Saturday)
   - Result: true → Apply "Free shipping"

## Cautions
- Ensure all six facts are used exactly once across the three conditions.
- Prioritize conditions in the order specified.
- Current observations and environment feedback always override this skill.