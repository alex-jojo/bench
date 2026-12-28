# Gift Box Packing for Courier and Member Status

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a courier delivery order with a member status, ensuring the box is sealed only when all required items are present.

## Possible Strategies
1. **Identify required items** based on the current order attributes: `courier: true`, `member: true`, `birthday: false`, `first_order: false`, `gift_wrap: false`.
2. **Pack one unit of each required item** using the `pack(item)` tool.
3. **Seal the box** only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb10-r12**: Courier delivery with no birthday requires items `a (Tea)`, `b (Cookies)`, and `f (Extra cushioning pad)`.
- **multi-select-gb10-r14**: Member status requires `x (Brand sticker)`.
- **multi-select-gb10-r07**: Courier delivery requires `y (Coaster)`.

## Execution Checklist
1. **Check attributes**: `courier: true`, `member: true`, `birthday: false`, `first_order: false`, `gift_wrap: false`.
2. **Pack required items**:
   - `a (Tea)` – Required for courier delivery with no birthday.
   - `b (Cookies)` – Required for courier delivery with no birthday.
   - `f (Extra cushioning pad)` – Required for courier delivery.
   - `x (Brand sticker)` – Required for member status.
   - `y (Coaster)` – Required for courier delivery.
3. **Seal the box** after confirming exactly one unit of each required item is present.

## Cautions
- **Assumptions**: Courier and member attributes are correctly applied; overrides other attributes like birthday or gift_wrap unless specified.
- **Unresolved cases**: `d (Tasting sample)` and `e (Decorative ribbon)` are not required based on current attributes.
- **Environment feedback**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.