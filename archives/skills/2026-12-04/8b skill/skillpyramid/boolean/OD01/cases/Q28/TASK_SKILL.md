# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the first true condition from a sequence of ordered facts.

## Possible Strategies
Evaluate the three ordered conditions (e, d, f) in sequence using the `cny-20-off-condition-check` skill. If any condition is true, apply the corresponding promotion. If all are false, use the default "No promotion".

## Retrieved Lessons
- Use `cny-20-off-condition-check` to evaluate store-brand items (e), subtotal thresholds (d), and weekend orders (f) in sequence.
- Prioritize conditions as e → d → f when checking for "CNY 20 off" eligibility.
- Avoid using membership status (b) or app usage (c) for this specific promotion logic.

## Execution Checklist
1. Confirm the order includes a store-brand item (e = true)
2. Check if the subtotal meets CNY 200 threshold (d = true)
3. Verify if the order was placed on a weekend (f = true)
4. Apply "CNY 20 off" for the first true condition in sequence
5. Default to "No promotion" if all conditions are false

## Cautions
- This framework assumes conditions are evaluated in the order e → d → f
- Does not account for overlapping promotions or overrides
- Requires explicit condition ordering as defined in the task structure

Current observations and environment feedback always override this skill.