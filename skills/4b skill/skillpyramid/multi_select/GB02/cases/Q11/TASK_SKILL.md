# Gift Box Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes (birthday, member, first_order, gift_wrap, courier) and seal the box when all required items are packed exactly once.

## Possible Strategies
1. Evaluate each shelf item against the five attributes to determine if it is required by up to two attributes.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **gift-box-packing-policy**: Items are packed based on attribute conditions (e.g., member true requires a and x, gift_wrap true requires e).
- **multi-select-gb02-r15**: When member is true and gift_wrap is false, a and x are required.
- **multi-select-gb02-r07**: When gift_wrap is true, e is required. When first_order is true and gift_wrap is true, b is required (but not applicable here).

## Execution Checklist
1. **Check order attributes**: birthday=false, member=true, first_order=false, gift_wrap=true, courier=true.
2. **Determine required items**:
   - **a (Tea)**: Required by member=true.
   - **x (Brand sticker)**: Required by member=true.
   - **e (Decorative ribbon)**: Required by gift_wrap=true.
3. **Pack one unit of each required item**:
   - Call `pack("a")`
   - Call `pack("x")`
   - Call `pack("e")`
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- Do not assume items are required based on attribute names alone; verify against the fixed packing policy.
- Ensure no extra items are packed. Items not required by any attribute (e.g., b, c, d, f, y) should not be included.
- The sealed box must contain exactly one unit of each required item and no other items.