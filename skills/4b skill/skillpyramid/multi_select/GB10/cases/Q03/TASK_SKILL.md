# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a gift box based on order attributes like birthday, member, and first_order.

## Possible Strategies
1. Identify required items based on order attributes:
   - Birthday: Include birthday card (c)
   - Member: Include brand sticker (x)
   - First Order: Include extra cushioning pad (f)
   - First Order and Member: Include tea (a), cookies (b), tasting sample (d)
2. Pack each required item once.
3. Seal the box after packing all required items.

## Retrieved Lessons
- Birthday occasion requires a birthday card (c).
- Member status requires a brand sticker (x).
- First order requires extra cushioning pad (f).
- First order and member status together require tea (a), cookies (b), and tasting sample (d).

## Execution Checklist
- Check order attributes: birthday, member, first_order.
- Pack birthday card (c) if birthday is true.
- Pack brand sticker (x) if member is true.
- Pack extra cushioning pad (f) if first_order is true.
- Pack tea (a), cookies (b), and tasting sample (d) if first_order and member are true.
- Seal the box after packing all required items.

## Cautions
- Do not pack extra items not required by the attributes.
- Ensure exactly one unit of each required item is packed.
- Current observations and environment feedback always override this skill.