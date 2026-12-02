# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based gift box packing with default rules when all order attributes are false. Ensures exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. Evaluate each shelf item against the five attributes (birthday, member, first_order, gift_wrap, courier). 
2. Pack items only if any attribute is true. 
3. Seal the box when no items are required (all attributes false).

## Retrieved Lessons
- **attribute-driven-gift-box-packing-pattern**: Confirms that items are required based on up to two attributes. 
- **gift-box-packing-attribute-pattern**: Highlights that items like `c` (Birthday card) depend on `birthday`, `a` (Tea) and `b` (Cookies) on `first_order`, etc.
- **multi-select-gb04-r01**: Notes that items like `c`, `b`, `a`, `d`, `f`, and `y` are required in specific attribute combinations, but not when all are false.

## Execution Checklist
- **Check order attributes**: All are false (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`).
- **Evaluate shelf items**: None meet any attribute condition (e.g., `c` only if `birthday` is true, `a` only if `first_order` is true).
- **Pack items**: No items are required. Box remains empty.
- **Seal box**: Only allowed when the box contains exactly one unit of each required item (none in this case).

## Cautions
- **Default rules**: Assumes no items are required when all attributes are false. Overrides any explicit item requirements from the order slip.
- **Attribute dependencies**: If any attribute were true, corresponding items (e.g., `c` for `birthday`, `a`/`b` for `first_order`) would be required.
- **Sealing condition**: Must wait until the box contains exactly one unit of each required item. If no items are required, sealing is allowed immediately.