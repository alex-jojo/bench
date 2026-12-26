# Gift Box Packing for First-Order Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for first-time customers based on fixed store policy, including items a (Tea), b (Cookies), and d (Tasting sample) when first_order is true, while excluding other items unless conditionally required.

## Possible Strategies
1. Apply profile-specific rules for first_order: include items a, b, d unconditionally.
2. Use conditional-item-inclusion logic for other attributes (birthday, gift_wrap, courier) if they were true.
3. Exclude items not explicitly required by the profile or conditions.

## Retrieved Lessons
- multi-select-gb03-r12: First-order profiles require a, b, d when first_order is true.
- multi-select-gb03-r09: Excludes y (Coaster) in first-order profiles unless additional conditions are met.
- multi-select-gb03-r20: Confirms a, b, d are packed when first_order is true regardless of other attributes.

## Execution Checklist
1. Confirm current order attributes: first_order is true, birthday is false, gift_wrap is false, courier is false.
2. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** using `pack("a")`, `pack("b")`, `pack("d")`.
3. Verify no other items are included (e.g., exclude c, e, f, x, y based on current attribute values).
4. Call `seal()` when exactly three items (a, b, d) are in the box with no duplicates or extraneous items.

## Cautions
- Do not include items c, e, f, x, or y unless their conditions (birthday, gift_wrap, courier) are explicitly true.
- Ensure exactly one unit of each required item is packed (no extra copies).
- Excluding y (Coaster) is profile-specific and must not be generalized.
- Verify the box is sealed only when all required items are present and no unneeded items are included.

Current observations and environment feedback always override this skill.