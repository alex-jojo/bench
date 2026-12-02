# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift box packing for orders with specific customer attributes (birthday, gift wrap, first_order, member, courier).

## Possible Strategies
1. Evaluate each shelf item against the five attributes to determine if it's required.
2. Pack exactly one unit of each required item.
3. Seal the box only after confirming it contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **attribute-driven-gift-packing-pattern**: Use attribute combinations to determine required items.
- **multi-select-gb11-r14**: Gift wrap requires `d` (Tasting sample) and `e` (Decorative ribbon).
- **multi-select-gb11-r10**: Birthday and gift wrap require `c` (Birthday card), `a` (Tea), `b` (Cookies), `d`, `e`.

## Execution Checklist
- **Check attributes**: birthday=true, gift_wrap=true, first_order=true, member=true, courier=true.
- **Pack required items**:
  - `a` (Tea): Required by first_order and gift_wrap.
  - `b` (Cookies): Required by first_order and gift_wrap.
  - `c` (Birthday card): Required by birthday.
  - `d` (Tasting sample): Required by gift_wrap.
  - `e` (Decorative ribbon): Required by gift_wrap.
- **Call seal()** after confirming the box contains exactly one unit of each required item.

## Cautions
- Overpacking or underpacking based on attribute combinations may lead to failed task_success.
- Ensure all required items are included but no unnecessary items are added.
- Sealing must occur exactly when all required items are present. Do not seal prematurely or after extra items.
- Items like `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster) are not required in this profile.