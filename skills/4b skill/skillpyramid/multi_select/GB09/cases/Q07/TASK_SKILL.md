# Gift Box Packing Policy for Current Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on the current order attributes: birthday, first_order, and gift_wrap. Seal the box only when it contains exactly these items.

## Possible Strategies
1. Identify required items using the order attributes:
   - **a (Tea)**: Required if birthday or first_order is true.
   - **b (Cookies)**: Required if birthday or gift_wrap is true.
   - **c (Birthday card)**: Required if gift_wrap is true.
   - **e (Decorative ribbon)**: Required if gift_wrap is true.
   - **x (Brand sticker)**: Required if member is false.
   - **y (Coaster)**: Required if gift_wrap is true.
2. Pack each required item exactly once.
3. Seal the box only after confirming the box contains exactly the required items.

## Retrieved Lessons
- **gift-box-packing-policy**: Defines the core logic for determining required items based on order attributes.
- **multi-select-gb09-r11**: Confirms that items like x (Brand sticker) are required when member is false.
- **multi-select-gb09-r12**: Validates that items like y (Coaster) are required when gift_wrap is true.

## Execution Checklist
1. Check that the current order attributes match the required conditions:
   - birthday: true
   - first_order: true
   - gift_wrap: true
   - member: false
   - courier: false
2. Pack the following items exactly once:
   - a (Tea): Required by birthday or first_order.
   - b (Cookies): Required by birthday or gift_wrap.
   - c (Birthday card): Required by gift_wrap.
   - e (Decorative ribbon): Required by gift_wrap.
   - x (Brand sticker): Required by member being false.
   - y (Coaster): Required by gift_wrap.
3. Call `pack(a)`, `pack(b)`, `pack(c)`, `pack(e)`, `pack(x)`, and `pack(y)` in any order.
4. Call `seal()` only after confirming the box contains exactly these six items and no others.

## Cautions
- Only pack items that meet their required conditions (e.g., do not pack d or f in this case).
- Ensure no extra items are packed; any unneeded item or extra copy results in a failed seal.
- The policy is based on the current attributes, not historical episodes. Adjustments may be needed if the environment behaves unexpectedly.
- Sealing is restricted to the exact packing state; do not seal until the box contains exactly the required items.