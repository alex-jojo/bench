# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on the order's conditions, prioritizing the first true condition and defaulting to \"No promotion\" if none apply.

## Possible Strategies
Evaluate the three conditions in order: first-order status (a), app usage (c), and weekend placement (f). If any condition is true, apply the corresponding promotion. If all are false, use the default \"No promotion\".

## Retrieved Lessons
- OD-od04-h12: \"Double points\" applies when the customer's first order status (a) is true.
- OD-od04-h07: \"Free shipping\" applies when the order includes a store-brand item (e) and is placed on Saturday (f).
- OD-od04-h08: \"Double points\" applies when the customer is a Member (b) and the first order status (a) is false.

## Execution Checklist
1. **Check first-order status (a):** 
   - If true, apply \"Double points\".
   - If false, proceed to next condition.

2. **Check app usage (c):** 
   - If true, apply \"CNY 20 off\".
   - If false, proceed to next condition.

3. **Check weekend placement (f):** 
   - If true, apply \"Free shipping\".
   - If false, default to \"No promotion\".

## Cautions
- Conditions must be checked in strict order (a → c → f).
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions and default.
- If the order includes a store-brand item (e) and is placed on Saturday (f), \"Free shipping\" applies, but this is only checked after app usage (c) and first-order status (a).

Current observations and environment feedback always override this skill.