# Gift Box Packing for First-Time Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a first-time customer order (first_order: true) by including required items and sealing the box properly.

## Possible Strategies
- Identify required items based on order attributes (first_order: true, courier: false, etc.).
- Pack exactly one unit of each required item.
- Seal the box only after all required items are included and no unneeded items are present.

## Retrieved Lessons
- **multi-select-gb05-r14**: Confirms that when `first_order` is true, items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) are required. This applies to the current order profile (`first_order: true`).
- **multi-select-gb05-r15**: Indicates that `x` (Brand sticker) is not required when `gift_wrap` is false (as in this case).
- **multi-select-gb05-r03**: Emphasizes that items like `c` (Birthday card), `d` (Tasting sample), and others are not required when their conditional attributes (e.g., `birthday`, `courier`) are false.

## Execution Checklist
1. **Evaluate order attributes**: Confirm `first_order` is true, `courier` is false, `birthday` is false, `gift_wrap` is false, and `member` is false.
2. **Identify required items**:
   - **a (Tea)**: Required when `first_order` is true.
   - **b (Cookies)**: Required when `first_order` is true.
   - **d (Tasting sample)**: Required when `first_order` is true (per r14).
   - **Exclude unneeded items**:
     - **c (Birthday card)**: Not required (`birthday` is false).
     - **x (Brand sticker)**: Not required (`gift_wrap` is false).
     - **e, f, y**: No evidence of inclusion in this profile.
3. **Pack required items**: Use `pack('a')`, `pack('b')`, and `pack('d')` to add one unit of each.
4. **Seal the box**: Call `seal()` only when the box contains exactly one unit of `a`, `b`, and `d` and no other items.

## Cautions
- Do not assume items are required based on their names; strictly follow the packing policy rules derived from order attributes.
- Verify that no unneeded items (e.g., `x`, `c`) are packed, as they will earn 0 reward and invalidate the box.
- Ensure sealing occurs only after all required items are included and no extras are present.

Current observations and environment feedback always override this skill.