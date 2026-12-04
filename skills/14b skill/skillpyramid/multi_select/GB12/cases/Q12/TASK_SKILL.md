# Gift Box Packing for Birthday, First Order, and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items based on the order attributes: `birthday`, `first_order`, `courier`, and `gift_wrap`, ensuring exactly one unit of each required item is included and no extraneous items are added.

## Possible Strategies
1. Evaluate each shelf item against the order attributes using predefined rules derived from historical packing policies.
2. Use conditional checks for attribute-driven item inclusion (e.g., `first_order` → items a, b, d; `gift_wrap` → item e; `courier` → item f; `birthday` → item c via reuse).
3. Seal the box only after confirming all required items are present and no extras are included.

## Retrieved Lessons
- **multi-select-gb12-r03**: Items a (Tea), b (Cookies), and d (Tasting sample) are required if `first_order` is true. Item f (Extra cushioning pad) is required if `courier` is true.
- **multi-select-gb12-r20**: Item e (Decorative ribbon) is required if `gift_wrap` is true. Item c (Birthday card) is conditionally included if `birthday` is true via the `check-birthday-include-c` logic.
- **multi-select-gb12-r07**: Ensures no unneeded items (e.g., `x`, `y`) are included, relying on attribute-specific rules.

## Execution Checklist
1. Confirm `first_order` is true → pack one unit each of **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.
2. Confirm `courier` is true → pack one unit of **f (Extra cushioning pad)**.
3. Confirm `gift_wrap` is true → pack one unit of **e (Decorative ribbon)**.
4. Confirm `birthday` is true → [reuse skill: `check-birthday-include-c` | provides: pack one unit of **c (Birthday card)**].
5. Ensure no other items (e.g., `x`, `y`) are included.
6. Call `seal()` only when the box contains exactly one unit of **a, b, c, d, e, f** and no other items.

## Cautions
- Do not add items not explicitly required by the current attribute combination (e.g., `x`, `y`, `g`).
- Ensure exactly one unit of each required item is packed; duplicates or omissions invalidate the box.
- Verify attribute conditions (`first_order`, `courier`, `gift_wrap`, `birthday`) are met before including items.
- If `check-birthday-include-c` fails or returns an error, do not add item `c` to the box.

Current observations and environment feedback always override this skill.