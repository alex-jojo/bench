# Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs items according to specific order attributes when their conditions are met. Focus on first_order, courier, gift_wrap, birthday, and member attributes to determine required items.

## Possible Strategies
1. Check each shelf item against order attributes to determine required items.
2. Pack exactly one unit of each required item.
3. Seal the box when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-packing**: Use attributes to determine required items.
- **multi-select-gb06-r05**: For first_order: pack a (Tea), b (Cookies), and d (Tasting sample).
- **multi-select-gb06-r08**: For first_order: pack b (Cookies) and d (Tasting sample) when courier or gift_wrap are true.

## Execution Checklist
- **Check order attributes**: first_order is true, so pack a, b, d.
- **Pack items**: Call `pack("a")`, `pack("b")`, `pack("d")`.
- **Seal box**: Call `seal()` only after confirming the box contains exactly a, b, d.

## Cautions
- Do not assume items are required based on attribute names. Verify each item against all applicable attributes.
- Ensure no extra items are packed. Only include items required by the current order attributes.
- Current observations and environment feedback always override this skill.