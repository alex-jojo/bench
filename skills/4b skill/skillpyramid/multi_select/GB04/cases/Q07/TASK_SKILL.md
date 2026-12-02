# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based gift box composition for orders with defined attributes (birthday, first_order, member, gift_wrap, courier) that determine item inclusion.

## Possible Strategies
1. Evaluate each shelf item against the five attributes to determine inclusion.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-gift-box-packing-pattern**: Use attributes to determine required items (birthday → c, gift_wrap → e, member → x).
- **multi-select-gb04-r01**: Include c (Birthday card) when birthday is true, e (Decorative ribbon) when gift_wrap is true, and x (Brand sticker) when member is true.
- **multi-select-gb04-r05**: Include x (Brand sticker) when member is true, but exclude other items unless attributes explicitly require them.

## Execution Checklist
1. **Check attributes**:
   - If `birthday` is true → include `c` (Birthday card).
   - If `gift_wrap` is true → include `e` (Decorative ribbon).
   - If `member` is true → include `x` (Brand sticker).
2. **Pack required items**:
   - Call `pack("c")`, `pack("e")`, and `pack("x")` once each.
3. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- Avoid adding unneeded items (e.g., a, b, y, d, f) unless attributes explicitly require them.
- Ensure exactly one unit of each required item (c, e, x) is present.
- Do not seal until all required items are packed and no extras are added.
- Current observations and environment feedback always override this skill.