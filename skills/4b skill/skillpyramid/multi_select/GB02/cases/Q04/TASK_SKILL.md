# Gift Packing Based on Order Attributes for First Order Member

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that orchestrates gift packing by evaluating boolean order attributes (member, first_order) to determine required items and ensure proper sealing.

## Possible Strategies
1. Identify required items based on member and first_order attributes.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of every required item and no others.

## Retrieved Lessons
- **member and first_order true**: Require "a (Tea)" and "b (Cookies)" as per multi-select-gb02-r04.
- **No gift_wrap or courier**: Exclude items linked to these attributes (e.g., "e (Decorative ribbon)", "f (Extra cushioning pad)").
- **Birthday false**: Exclude "c (Birthday card)".

## Execution Checklist
- Check if `member` and `first_order` are true (they are).
- Pack `a` (Tea) once.
- Pack `b` (Cookies) once.
- Seal the box after confirming exactly one unit of each required item.

## Cautions
- Ensure no extra items are packed (e.g., "d (Tasting sample)", "x (Brand sticker)", "y (Coaster)") unless confirmed by evidence.
- Sealing is prohibited until all required items are confirmed.
- Current environment feedback always overrides this skill.