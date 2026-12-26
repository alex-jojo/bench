# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes (birthday, member, first_order, gift_wrap, courier) using the store's fixed policy.

## Possible Strategies
1. Evaluate each shelf item against order attributes using the store's policy.
2. Pack exactly one unit of each required item.
3. Seal the box only when all required items are present and no unneeded items are included.

## Retrieved Lessons
- **multi-select-gb08-r09**: When gift_wrap is true, pack decorative ribbon (e). When courier is true, include extra cushioning pad (f).
- **multi-select-gb08-r11**: When member is true and gift_wrap is true, include items a (Tea) and b (Cookies).
- **multi-select-gb08-r19**: When member is true, include items a (Tea), b (Cookies), and d (Tasting sample) unless excluded by other attributes.

## Execution Checklist
1. **Pack decorative ribbon (e)** if gift_wrap is true.
2. **Pack extra cushioning pad (f)** if courier is true.
3. **Pack Tea (a) and Cookies (b)** if member is true and gift_wrap is true.
4. **Exclude Tasting sample (d)** if gift_wrap is true (per r09).
5. **Seal the box** only when containing exactly one unit of required items (a, b, e, f) and no unneeded items.

## Cautions
- Do not assume item requirements based on item names alone; policy may have non-intuitive rules.
- Courier delivery specifically triggers extra cushioning pad (f) inclusion.
- Conflicting rules (e.g., member vs. gift_wrap) require prioritizing explicit exclusions (e.g., gift_wrap excludes d).
- Verify that no unneeded items (c, d, x, y) are included in the box.

Current observations and environment feedback always override this skill.