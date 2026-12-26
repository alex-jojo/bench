# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a gift box based on order attributes, then seal the box when all required items are included.

## Possible Strategies
1. Evaluate shelf items against order attributes (gift_wrap, member, birthday, first_order) using conditional rules.
2. Pack exactly one unit of each item required by the attributes.
3. Seal the box only after confirming all required items are included and no extras are present.

## Retrieved Lessons
- **Conditional Inclusion Logic**: Use attribute-based rules to determine required items:
  - **Item 'a' (Tea)**: Required if `member` is true.
  - **Item 'b' (Cookies)**: Required if `member` is true.
  - **Item 'd' (Tasting sample)**: Required if `gift_wrap` is true.
  - **Item 'e' (Decorative ribbon)**: Required if `gift_wrap` is true.
  - **Other items** (c, f, x, y): Not required under current profile (`birthday`/`first_order`/`courier` are false).

## Execution Checklist
- **Check order attributes**: Confirm `gift_wrap` = true, `member` = true, `birthday` = false, `first_order` = false, `courier` = false.
- **Pack required items**:
  - Call `pack("a")` (Tea) - required due to `member` = true.
  - Call `pack("b")` (Cookies) - required due to `member` = true.
  - Call `pack("d")` (Tasting sample) - required due to `gift_wrap` = true.
  - Call `pack("e")` (Decorative ribbon) - required due to `gift_wrap` = true.
- **Seal the box**: Call `seal()` only after confirming the box contains exactly `a`, `b`, `d`, and `e` with no extras.

## Cautions
- **Avoid overpacking**: Do not include items like 'c' (Birthday card) or 'f' (Cushioning pad) unless their specific conditions (e.g., `birthday` = true or `courier` = true) are met.
- **Profile-specific rules**: The current profile (`gift_wrap` = true, `member` = true) excludes items dependent on `first_order` or `courier`.
- **Sealing condition**: Ensure the box contains exactly the required items before sealing to avoid task failure.