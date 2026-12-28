# Gift Box Packing for First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order customer, adhering to the store's fixed packing policy based on order attributes.

## Possible Strategies
1. Identify required items based on order attributes (first_order: true, birthday: false, gift_wrap: false, courier: false).
2. Pack each required item once.
3. Seal the box when all required items are packed.

## Retrieved Lessons
- **multi-select-gb01-r06**: For first_order, items a (Tea) and b (Cookies) are required.
- **multi-select-gb01-r20**: For first_order with courier true, items a, b, and f (Extra cushioning pad) are required. However, since courier is false in this case, f is not required.
- **multi-select-gb01-r02**: For first_order with birthday true, items a, b, and f are required. Since birthday is false, only a and b are required.

## Execution Checklist
1. **Check order attributes**: first_order is true, birthday is false, gift_wrap is false, courier is false.
2. **Identify required items**:
   - **a (Tea)**: Required for first_order.
   - **b (Cookies)**: Required for first_order.
   - **c (Birthday card)**: Not required (birthday is false).
   - **d (Tasting sample)**: Not required (no evidence).
   - **e (Decorative ribbon)**: Not required (gift_wrap is false).
   - **f (Extra cushioning pad)**: Not required (courier is false).
   - **x (Brand sticker)**: Not required (member is false).
   - **y (Coaster)**: Not required (no evidence).
3. **Pack items a and b** using the `pack(item)` tool.
4. **Seal the box** using the `seal()` tool after confirming exactly one unit of each required item is present.

## Cautions
- Assumes store policy aligns with first_order requiring a (Tea) and b (Cookies). Adjust if attributes override this logic.
- Ensure no extra items are packed, as this may result in task_success: false.
- Verify that the box contains exactly one unit of each required item before sealing.