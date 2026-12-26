# Gift Packing for Courier, First Order, and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for courier delivery, first order, and gift wrap, adhering to the policy of using up to two attributes per item.

## Possible Strategies
1. Identify required items based on the current order attributes (courier: true, first_order: true, gift_wrap: true).
2. Pack one unit of each required item.
3. Seal the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Attribute combinations**: Items are required based on up to two attributes (e.g., courier and gift_wrap).
- **Courier delivery**: Requires items like decorative ribbon (e) and coaster (y).
- **First order**: Requires items like tea (a) and cookies (b).
- **Gift wrap**: Requires items like extra cushioning pad (f) and decorative ribbon (e).

## Execution Checklist
- **Check attributes**: Confirm courier: true, first_order: true, gift_wrap: true.
- **Pack required items**:
  - `a` (Tea): Required for courier delivery.
  - `b` (Cookies): Required for first order.
  - `e` (Decorative ribbon): Required for gift wrap.
  - `f` (Extra cushioning pad): Required for courier and gift wrap.
  - `y` (Coaster): Required for courier delivery.
- **Seal the box** only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- Ensure no items are packed beyond required attributes.
- Verify attribute values match current order profile.
- Avoid packing items that are never required under any attribute combination.
- Do not seal the box until the box contains exactly one unit of each required item.