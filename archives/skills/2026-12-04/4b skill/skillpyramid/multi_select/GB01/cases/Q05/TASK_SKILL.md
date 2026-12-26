# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes and seal the box when it contains exactly one unit of each required item.

## Possible Strategies
1. Evaluate each shelf item against the order attributes to determine if it is required (always, based on two attributes, or never).
2. Pack required items one by one, ensuring no extra copies are added.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-packing-policy-based-on-order-attributes**: Defines the core policy of evaluating items against attributes and enforcing sealing rules.
- **multi-select-gb01-r10**: Specifies that items like `a` (Tea), `b` (Cookies), `e` (Ribbon), `f` (Cushioning pad) are required based on specific attributes.
- **multi-select-gb01-r12**: Clarifies that items like `c` (Birthday card) are required only when `birthday` is true.
- **multi-select-gb01-r09**: Highlights that items like `a` and `b` are required when `first_order` is true.

## Execution Checklist
1. **Check order attributes**: Confirm `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` values.
2. **Evaluate each shelf item**:
   - `a` (Tea): Required if `member` is true.
   - `b` (Cookies): Required if `member` is true.
   - `c` (Birthday card): Required if `birthday` is true.
   - `d` (Tasting sample): Never required.
   - `e` (Ribbon): Required if `gift_wrap` is true.
   - `f` (Cushioning pad): Required if `courier` is true.
   - `x` (Brand sticker): Never required.
   - `y` (Coaster): Never required.
3. **Pack required items**: Call `pack(item)` for each required item once.
4. **Seal the box**: Call `seal()` only when the box contains exactly one unit of each required item and no others.

## Cautions
- **Attribute dependencies**: Items are required based on at most two attributes. Ensure no item is packed unless explicitly required.
- **No extra items**: Do not add unneeded items or extra copies of required items.
- **Sealing conditions**: Sealing is only allowed when the box meets the exact requirements (one unit of each required item, no extras).
- **Current attributes**: In this case, all attributes are false, so no items are required. The box remains empty, and sealing is allowed.

Current observations and environment feedback always override this skill.