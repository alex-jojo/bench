# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (gift_wrap, member, courier) and seal the box.

## Possible Strategies
1. **Evaluate Order Attributes**: Check the current order's attributes (gift_wrap, member, courier).
2. **Determine Required Items**: Based on the attributes, select items that are required by the store's fixed packing policy.
3. **Pack Items**: Use the `pack(item)` tool to add each required item once.
4. **Seal Box**: Use the `seal()` tool when the box contains exactly one unit of each required item.

## Retrieved Lessons
- **Gift Wrap (true)**: Requires a decorative ribbon (e) for wrapping.
- **Member (true)**: Requires a brand sticker (x) for identification.
- **Courier (true)**: Requires extra cushioning pad (f) for protection during delivery.
- **Gift Wrap (true)**: Requires tasting sample (d) and cookies (b), tea (a) as per policy.
- **Courier (true)**: Requires tasting sample (d) as a mandatory item.

## Execution Checklist
- **Check Order Attributes**: Confirm courier, gift_wrap, and member status.
- **Identify Required Items**: 
  - Decorative ribbon (e) for gift_wrap.
  - Brand sticker (x) for member.
  - Extra cushioning pad (f) for courier.
  - Tasting sample (d), Tea (a), Cookies (b) for gift_wrap.
- **Pack Items**: Call `pack("e")`, `pack("x")`, `pack("f")`, `pack("d")`, `pack("a")`, and `pack("b")`.
- **Seal Box**: Call `seal()` after confirming the box has exactly one unit of each required item.

## Cautions
- Ensure no extra items are added beyond the required ones.
- Verify that the box is sealed only when it contains exactly one unit of each required item.
- Adjust if the store's policy includes additional items based on attributes not explicitly mentioned here.