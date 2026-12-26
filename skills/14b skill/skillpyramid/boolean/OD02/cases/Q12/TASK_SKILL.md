# Promotion Evaluation Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate a sequence of three ordered conditions (each defined by specific fact combinations) to determine the first applicable promotion, defaulting to "No promotion" if none apply.

## Possible Strategies
1. Parse the order facts into boolean variables (a-f).
2. Evaluate the three conditions in sequence using the order's facts.
3. Apply the first matching promotion or the default if all conditions are false.

## Retrieved Lessons
- **ordered-condition-promotion-evaluation**: Provides a structured approach to evaluate conditions in order, ensuring the first true condition is applied.
- **OD-od02-h07**: Highlights that conditions like `a AND d` (first order + subtotal ≥ 200) trigger "CNY 20 off" but are not relevant here.
- **OD-od02-h13**: Demonstrates that `c AND f` (app + weekend) triggers "Free shipping" when valid, which applies here.

## Execution Checklist
1. **Parse Facts**:
   - a: `prior_completed_orders == 0` → **false** (2 orders).
   - b: `membership_status == "Member"` → **false** ("Regular customer").
   - c: `order_channel == "App"` → **true**.
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → **false** (86 CNY).
   - e: `product_brands == "Store-brand"` → **false** ("Third-party brands only").
   - f: `order_day == "Saturday" or "Sunday"` → **true**.

2. **Evaluate Conditions**:
   - **Condition 1**: Likely `a AND d` → **false** (a and d are false).
   - **Condition 2**: Likely `c AND f` → **true** (app + weekend).
   - **Condition 3**: Likely `e OR b` → **false** (both e and b are false).

3. **Apply Promotion**:
   - The first true condition (`c AND f`) corresponds to **"Free shipping"**.

## Cautions
- Ensure conditions are evaluated in the correct order (as defined by the task).
- Do not assume conditions not explicitly stated in the task.
- The default "No promotion" applies only if all three conditions are false.

Current observations and environment feedback always override this skill.