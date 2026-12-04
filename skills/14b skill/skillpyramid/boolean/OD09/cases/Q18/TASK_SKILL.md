# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct promotion from a standardized condition evaluation sequence for orders with specific characteristics.

## Possible Strategies
Evaluate three ordered conditions using facts a-f, prioritizing first-order member status, then store-brand items with subtotal, then weekend orders, defaulting to no promotion if none apply.

## Retrieved Lessons
- **OD-od09-h05**: First-order member triggers "Double points" if a AND b are true.
- **od-od09-h12**: No promotion when membership is true but subtotal <200 and no store-brand items.
- **od-od09-h02**: First-order app users with sufficient subtotal trigger promotions based on condition priority.

## Execution Checklist
1. Check if the customer is a first-time order (a = true) AND a member (b = true). If true, apply "Double points".
2. If not, check if the merchandise subtotal is ≥ CNY 200 (d = true) AND the order includes a store-brand item (e = true). If true, apply "Free shipping".
3. If not, check if the order was placed on a weekend (f = true) AND via the app (c = true). If true, apply "CNY 20 off".
4. If none of the above conditions are met, apply the default "No promotion".

## Cautions
- Must strictly follow condition evaluation order; cannot assume condition order from retrieved skills.
- Must handle all six facts exactly once across conditions.
- The promotion is determined by the first true condition in the ordered sequence.

Current observations and environment feedback always override this skill.