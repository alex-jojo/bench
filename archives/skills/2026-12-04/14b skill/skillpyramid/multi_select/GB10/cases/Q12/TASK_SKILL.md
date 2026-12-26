# Gift Box Packing for First-Order Courier Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for first-time customers using courier delivery, ensuring exactly one unit of required items based on order attributes.

## Possible Strategies
Determine required items based on first_order and courier attributes, pack each once, and seal the box. Reuse atomic rules for conditional packing of items tied to these attributes.

## Retrieved Lessons
- **multi-select-gb10-r18** confirms that `first_order: true` requires item `d` (Tasting sample) and `courier: true` requires item `f` (Extra cushioning pad). It also states that `first_order: true` triggers item `b` (Cookies) when combined with `gift_wrap: true` or standalone.
- **multi-select-gb10-r01** highlights that items not explicitly tied to order attributes (e.g., `a`, `y`) should be avoided unless confirmed required.
- **multi-select-gb10-r13** notes that `first_order: true` may imply standard items like `d` (Tasting sample), but only items explicitly tied to attributes should be included.

## Execution Checklist
1. Confirm order attributes: `first_order: true`, `courier: true`, `birthday: false`, `gift_wrap: false`.
2. Pack item `d` (Tasting sample) exactly once (required by `first_order: true`).
3. Pack item `b` (Cookies) exactly once (required by `first_order: true`).
4. Pack item `f` (Extra cushioning pad) exactly once (required by `courier: true`).
5. Avoid packing items not explicitly tied to these attributes (e.g., `a`, `c`, `e`, `x`, `y`).
6. Seal the box only when exactly one unit of each required item (`b`, `d`, `f`) is present and no extras are added.

## Cautions
- Do not include items like `a` (Tea) or `e` (Decorative ribbon) unless explicitly required by attributes.
- Ensure no extra copies of required items are added (e.g., second `b`, `d`, or `f`).
- Verify that `seal()` is called only after all required items are packed and no unneeded items are present.

Current observations and environment feedback always override this skill.