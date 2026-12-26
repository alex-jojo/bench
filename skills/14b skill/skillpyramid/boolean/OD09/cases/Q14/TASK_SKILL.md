# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate conditions in sequence using fact combinations, prioritizing the first true condition. Use retrieved lessons to infer likely condition mappings based on historical examples.

## Retrieved Lessons
- promotion-assignment-sequential-evaluation: Provides foundation for ordered condition evaluation pattern
- OD-od09-h03: Demonstrates fact parsing for promotion conditions (e.g., `a AND d` → "CNY 20 off")
- OD-od09-h14: Shows handling of merchandise subtotal and prior orders (`b AND d` → "CNY 20 off")
- OD-od09-h11: Indicates membership and subtotal combination (`b AND d` → "Double points")
- OD-od09-h12: Clarifies that membership alone (`b`) may trigger "Double points" without other conditions
- OD-od09-h13: Suggests weekend orders with membership and first-time status (`a AND b AND f`) → "CNY 20 off"

## Execution Checklist
1. Parse order facts:
   - `a`: prior_completed_orders = 0 (true)
   - `b`: membership_status = "Member" (true)
   - `c`: order_channel = "App" (true)
   - `d`: merchandise_subtotal ≥ 200 (true)
   - `e`: product_brands = "Includes a store-brand item" (true)
   - `f`: order_day = "Saturday" or "Sunday" (false)

2. Evaluate conditions in order:
   - **Condition 1**: Likely `a AND d` (first order + subtotal ≥ 200) → "CNY 20 off" (based on OD-od09-h03)
   - **Condition 2**: Likely `b AND e` (member + store-brand item) → "Free shipping" (inferred from fact usage)
   - **Condition 3**: Likely `c AND f` (app + weekend) → "Double points" (inferred from fact usage)

3. Apply the first true condition:
   - `a AND d` is true (first order and subtotal ≥ 200), so "CNY 20 off" is applied before checking other conditions.

4. Default to "No promotion" if all conditions are false.

## Cautions
- Strictly follow condition evaluation order as defined in the task structure.
- Ensure each fact is used exactly once across conditions (e.g., `b` cannot appear in multiple conditions).
- Handle membership status correctly: "Member" is distinct from "Regular customer".
- Verify that conditions align with historical examples (e.g., `b AND d` may trigger "Double points" or "CNY 20 off" depending on condition order).
- Avoid assuming conditions not explicitly supported by the task structure or historical feedback.

Current observations and environment feedback always override this skill.