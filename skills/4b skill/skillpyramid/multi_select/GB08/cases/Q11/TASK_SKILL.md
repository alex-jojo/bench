# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (member, gift_wrap, courier) and seal the box according to the store's fixed policy.

## Possible Strategies
1. Evaluate each shelf item against the order attributes (birthday, member, first_order, gift_wrap, courier).
2. Include items required by the current profile (member: true, gift_wrap: true, courier: true).
3. Exclude items not required by any applicable attribute.

## Retrieved Lessons
- **attribute-driven-gift-packing-policy**: Use fixed rules based on order attributes to determine required items.
- **multi-select-gb08-r14**: Pack items for profiles with gift_wrap and courier, but adjust for current member status.
- **multi-select-gb08-r02**: Include items for first-order customers with courier delivery, but skip if first_order is false.

## Execution Checklist
- Check order attributes: member (true), gift_wrap (true), courier (true).
- Include:
  - `a` (Tea) for member (true).
  - `b` (Cookies) for member (true).
  - `d` (Tasting sample) for courier (true).
  - `e` (Decorative ribbon) for gift_wrap (true).
  - `f` (Extra cushioning pad) for courier (true).
  - `x` (Brand sticker) for member (true).
  - `y` (Coaster) for courier (true).
- Exclude:
  - `c` (Birthday card) because birthday is false.
  - `g` (None) because no attributes require it.
- Call `pack(a)`, `pack(b)`, `pack(d)`, `pack(e)`, `pack(f)`, `pack(x)`, `pack(y)` in any order.
- Call `seal()` after all required items are packed once.

## Cautions
- Only pack items explicitly required by the attributes.
- Do not add extra items or omit required ones.
- Confirm the box contains exactly one unit of each required item before sealing.
- Current observations and environment feedback always override this skill.