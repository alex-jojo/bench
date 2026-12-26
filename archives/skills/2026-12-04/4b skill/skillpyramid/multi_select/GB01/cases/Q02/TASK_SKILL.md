# Gift Packing for Birthday with First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with birthday: true and first_order: true, ensuring the box contains no extra items and is sealed correctly.

## Possible Strategies
1. Identify required items based on order attributes (birthday, first_order).
2. Pack each required item once using the `pack(item)` tool.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Birthday and First Order**: Items `a` (Tea), `b` (Cookies), and `c` (Birthday card) are required when `birthday` and `first_order` are true.
- **No Gift Wrap or Courier**: Items `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster) are not required in this profile.
- **Fixed Policy**: Items are required based on up to two attributes, and sealing is only allowed when the box meets exact requirements.

## Execution Checklist
1. **Check order attributes**: Confirm `birthday` is true and `first_order` is true.
2. **Pack required items**:
   - Call `pack("a")` to add Tea.
   - Call `pack("b")` to add Cookies.
   - Call `pack("c")` to add Birthday card.
3. **Verify box contents**:
   - Ensure the box contains exactly one unit of `a`, `b`, and `c`.
   - Confirm no other items are present.
4. **Seal the box**:
   - Call `seal()` only after all required items are packed once.

## Cautions
- **Do not pack extra items**: Items like `d`, `e`, `f`, `x`, or `y` are not required in this profile and should not be included.
- **Sealing rules**: Sealing is only allowed when the box contains exactly one unit of each required item and no others.
- **Attribute dependencies**: If `gift_wrap` or `courier` were true, additional items might be required, but they are not in this case.
- **Policy adherence**: Ensure all packing decisions follow the fixed policy of requiring items based on up to two attributes.

Current observations and environment feedback always override this skill.