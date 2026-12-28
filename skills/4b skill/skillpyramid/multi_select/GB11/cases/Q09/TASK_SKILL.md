# Gift Box Packing for Birthday, Member, First Order, Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required item for a birthday order with member status, first purchase, and gift wrap. Seal the box only when it contains exactly one unit of each required item and no others.

## Possible Strategies
1. **Identify required items** based on order attributes: birthday (true), member (true), first_order (true), gift_wrap (true), courier (true).
2. **Pack** items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), and f (Extra cushioning pad).
3. **Seal** the box after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **Attribute-driven logic**: Items are required based on combinations of order attributes (e.g., member + first_order requires cookies and tea; courier + first_order requires tasting sample and cushioning pad; gift_wrap requires ribbon; birthday requires birthday card).
- **Member + first_order**: Cookies (b) and tea (a) are required.
- **Courier + first_order**: Tasting sample (d) and cushioning pad (f) are required.
- **Gift wrap**: Decorative ribbon (e) is required.
- **Birthday**: Birthday card (c) is required.

## Execution Checklist
1. **Pack** item `a` (Tea) if `member` is true and `first_order` is true.
2. **Pack** item `b` (Cookies) if `member` is true and `first_order` is true.
3. **Pack** item `c` (Birthday card) if `birthday` is true.
4. **Pack** item `d` (Tasting sample) if `courier` is true and `first_order` is true.
5. **Pack** item `e` (Decorative ribbon) if `gift_wrap` is true.
6. **Pack** item `f` (Extra cushioning pad) if `courier` is true and `first_order` is true.
7. **Seal** the box only after exactly one unit of each required item is packed and no extras are added.

## Cautions
- **Avoid** packing items not required by the attributes (e.g., x (Brand sticker), y (Coaster)).
- **Verify** that all required items are included based on the policy.
- **Do not** add extra items, as this will result in a failed task.
- **Seal** only when the box contains exactly one unit of each required item and no others.