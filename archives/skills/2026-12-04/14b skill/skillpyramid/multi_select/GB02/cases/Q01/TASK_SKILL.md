# Gift Box Packing for First-Time Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack required items for first-time customers (first_order = true) while adhering to conditional rules for ribbon/cushioning and avoiding extraneous items.

## Possible Strategies
1. Use conditional rules from retrieved skills to determine required items
2. Prioritize packing items a (Tea) and b (Cookies) for first_order = true
3. Exclude items not required by the packing policy (e.g., c, d, e, f, x, y in this context)
4. Verify no extra items are present before sealing

## Retrieved Lessons
- **pack-decorative-ribbon-and-cushioning-pad**: Ribbon (e) and cushioning (f) are conditionally required based on gift_wrap and courier attributes, which are false in this context
- **multi-select-gb02-r10**: First-time orders require items a (Tea) and b (Cookies) unconditionally when first_order = true

## Execution Checklist
1. Confirm order attributes: first_order = true, birthday = false, gift_wrap = false, courier = false
2. Pack one unit of item a (Tea) using `pack("a")`
3. Pack one unit of item b (Cookies) using `pack("b")`
4. Verify no other items (c, d, e, f, x, y) are required based on current attributes
5. Ensure the box contains exactly [a, b] with no duplicates or extras
6. Call `seal()` when all required items are present and no extraneous items exist

## Cautions
- Do not pack items c (Birthday card), d (Tasting sample), e (Ribbon), f (Cushioning), x (Sticker), or y (Coaster) when their conditional requirements (birthday, gift_wrap, courier) are false
- Ensure exactly one unit of a and b are present before sealing
- Verify the final box contains no items beyond the required ones

Current observations and environment feedback always override this skill.