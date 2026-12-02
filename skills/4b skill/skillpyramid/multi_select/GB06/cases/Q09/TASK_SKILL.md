# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for this order and seal the box based on customer order attributes (birthday, courier, first_order, gift_wrap, member).

## Possible Strategies
1. **Attribute Evaluation**: Analyze the values of order attributes (birthday, courier, first_order, gift_wrap, member).
2. **Item Inclusion Mapping**: Apply attribute-specific rules to determine which items to pack:
   - **a (Tea)**: Required by first_order or member
   - **b (Cookies)**: Required by first_order
   - **c (Birthday card)**: Required by birthday
   - **d (Tasting sample)**: Required by courier
   - **e (Decorative ribbon)**: Required by gift_wrap
   - **f (Extra cushioning pad)**: Required by courier
   - **x (Brand sticker)**: Required by member
   - **y (Coaster)**: Required by gift_wrap
3. **Conditional Combinations**: Apply profile-specific rules that combine attributes (e.g., first_order + gift_wrap, birthday + courier).
4. **Sealing**: Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-gift-packing**: Maps attributes to item inclusion rules.
- **gift-packing-based-on-order-attributes**: Defines item requirements based on order attributes.
- **multi-select-gb06-r05**: Specifies that first_order + member requires a, b, d, and x.
- **multi-select-gb06-r13**: Specifies that first_order + gift_wrap requires a, b, d, e.

## Execution Checklist
1. **Check Order Attributes**: Confirm birthday, courier, first_order, gift_wrap, and member are all true.
2. **Identify Required Items**:
   - **a (Tea)**: Required by first_order or member → Pack
   - **b (Cookies)**: Required by first_order → Pack
   - **c (Birthday card)**: Required by birthday → Pack
   - **d (Tasting sample)**: Required by courier → Pack
   - **e (Decorative ribbon)**: Required by gift_wrap → Pack
   - **f (Extra cushioning pad)**: Required by courier → Pack
   - **x (Brand sticker)**: Required by member → Pack
   - **y (Coaster)**: Required by gift_wrap → Pack
3. **Pack Items**: Call `pack(a)`, `pack(b)`, `pack(c)`, `pack(d)`, `pack(e)`, `pack(f)`, `pack(x)`, `pack(y)` once each.
4. **Verify Box State**: Ensure the box contains exactly one unit of each required item and no others.
5. **Seal Box**: Call `seal()` only when the box meets the criteria.

## Cautions
- **No Extra Items**: Ensure no items are packed beyond required attributes.
- **Sealing Conditions**: Seal only when the box contains exactly one unit of each required item and no others.
- **Attribute Overlaps**: Verify that no item is required by multiple attributes (e.g., member and first_order both trigger x).
- **Policy Compliance**: Adhere to the fixed packing policy of requiring items based on at most two attributes.