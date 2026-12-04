# Gift Box Policy (Conditional Inclusion)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes using attribute-based item inclusion rules for orders with specific profiles (e.g., gift wrap).

## Possible Strategies
Evaluate order attributes to determine required items via conditional logic, pack exactly one unit of each, and seal when complete.

## Retrieved Lessons
- **multi-select-gb06-r16**: Conditional logic for gift box packing profiles requires evaluating `gift_wrap` (includes `e`), `birthday` (includes `c`), `courier` (includes `f`), and `first_order` (includes `a` and `b`).
- **multi-select-gb06-r19**: Sealing protocol mandates no extraneous items (e.g., `d`, `x`, `y`) and exact unit counts.
- **multi-select-gb06-r08**: Atomic rules specify `e` (decorative ribbon) is required when `gift_wrap` is true.

## Execution Checklist
1. Confirm order attributes: `gift_wrap` is true, others are false.
2. Identify required items: `e` (decorative ribbon) per `gift_wrap` rule.
3. Pack `e` using `pack("e")`.
4. Seal the box with `seal()` only after exactly one unit of `e` is in the box and no other items.

## Cautions
- Strictly follow "exactly one unit" rule for required items.
- Exclude items not explicitly required by conditional rules (e.g., `d`, `x`, `y`).
- Failures may occur if items are omitted or added without attribute-based justification.

Current observations and environment feedback always override this skill.