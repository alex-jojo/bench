# Gift Box Packing for Member with Courier and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a member customer with courier delivery and gift wrap, following the store's fixed packing policy.

## Possible Strategies
1. Identify required items based on the order attributes: member = true, courier = true, gift_wrap = true.
2. Use the store's fixed policy to determine which shelf items are required.
3. Pack one unit of each required item and seal the box.

## Retrieved Lessons
- Member status (true) requires brand sticker (x) when courier and gift_wrap are true.
- Courier delivery (true) requires cushioning pad (f) and decorative ribbon (e) for gift wrapping.
- Gift wrap (true) confirms the need for decorative ribbon (e).
- Member status (true) requires cookies (b) and tea (a) when courier is true.
- Courier delivery (true) requires tasting sample (d).

## Execution Checklist
- Check order attributes: member = true, courier = true, gift_wrap = true.
- Pack one unit of each required item: a (Tea), b (Cookies), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker).
- Ensure the box contains exactly one unit of each required item.
- Call seal() when the box is correctly packed.

## Cautions
- Do not include items not required by the attributes (e.g., birthday card, coaster).
- Avoid extra packs or invalid calls.
- Confirm the box is sealed only when it contains exactly one unit of each required item.
- Current observations and environment feedback always override this skill.