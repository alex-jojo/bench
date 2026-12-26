# Gift Packing Based on Profile Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on customer order attributes (birthday, first_order, gift_wrap, member, courier) and seal the box when complete.

## Possible Strategies
1. **Attribute Evaluation**: Check the values of `birthday`, `first_order`, `gift_wrap`, `member`, and `courier`.
2. **Item Inclusion Mapping**: Apply attribute-specific rules to determine required items:
   - `a (Tea)` required by `first_order` or `member`.
   - `b (Cookies)` required by `first_order`.
   - `c (Birthday card)` required by `birthday`.
   - `d (Tasting sample)` required by `courier`.
   - `e (Decorative ribbon)` required by `gift_wrap`.
   - `f (Extra cushioning pad)` required by `courier`.
   - `x (Brand sticker)` required by `member`.
   - `y (Coaster)` required by `gift_wrap`.
3. **Conditional Combinations**: Apply profile-specific rules (e.g., `first_order + gift_wrap`).
4. **Sealing**: Seal only when box contains exactly one unit of each required item.

## Retrieved Lessons
- **attribute-driven-gift-packing**: Maps attributes to item inclusion rules.
- **gift-packing-based-on-order-attributes**: Defines conditions for required items.
- **multi-select-gb06-r05**: Confirms `c (Birthday card)` is required when `birthday` is true.
- **multi-select-gb06-r13**: Validates `e (Decorative ribbon)` and `y (Coaster)` are required for `gift_wrap`.

## Execution Checklist
1. **Check `birthday`**: If true, pack `c (Birthday card)`.
2. **Check `first_order`**: If true, pack `a (Tea)` and `b (Cookies)`.
3. **Check `gift_wrap`**: If true, pack `e (Decorative ribbon)` and `y (Coaster)`.
4. **Check `courier`**: If true, pack `d (Tasting sample)` and `f (Extra cushioning pad)`.
5. **Check `member`**: If true, pack `x (Brand sticker)`.
6. **Pack required items**: Call `pack(item)` for each required item.
7. **Seal box**: Call `seal()` only when box contains exactly one unit of each required item and no others.

## Cautions
- Only pack items explicitly required by attributes (e.g., `c` for `birthday`).
- Avoid overpacking (e.g., `x` is not required if `member` is false).
- Ensure `seal()` is called only when box meets criteria (exactly one unit of each required item).
- If `courier` is false, do not pack `d` or `f`.
- If `member` is false, do not pack `x`.
- Use `pack(item)` exactly once per required item.