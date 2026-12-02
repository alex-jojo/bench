# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box. The packing decision is based on the order attributes: birthday, member, first_order, gift_wrap, and courier.

## Possible Strategies
1. Evaluate each shelf item against the five attributes to determine if it's required according to the fixed packing policy.
2. Ensure exactly one unit of each required item is packed.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **"gift-box-packing-policy-framework"**: Used to determine required items based on attribute combinations.
- **"gift-box-packing-policy"**: Used to enforce sealing conditions.

## Execution Checklist
- **Check order attributes**: birthday is true, member is true, first_order is false, gift_wrap is false, courier is false.
- **Evaluate each item**:
  - **a (Tea)**: Required when member is true and first_order is true. First_order is false → **Not required**.
  - **b (Cookies)**: Required when member is true and first_order is true. First_order is false → **Not required**.
  - **c (Birthday card)**: Required when birthday is true → **Required**.
  - **d (Tasting sample)**: Required when courier is true. Courier is false → **Not required**.
  - **e (Decorative ribbon)**: Required when gift_wrap is true. Gift_wrap is false → **Not required**.
  - **f (Extra cushioning pad)**: Required when first_order is true. First_order is false → **Not required**.
  - **x (Brand sticker)**: Required when courier is true. Courier is false → **Not required**.
  - **y (Coaster)**: Never required → **Not required**.
- **Pack only required items**: c (Birthday card).
- **Seal** the box after packing exactly one unit of c.

## Cautions
- Only use attributes explicitly mentioned in the order slip.
- Avoid adding items not required by the policy.
- Ensure exactly one unit per required item.
- Do not seal until the box contains exactly one unit of each required item with no extras.
- Current observations and environment feedback always override this skill.