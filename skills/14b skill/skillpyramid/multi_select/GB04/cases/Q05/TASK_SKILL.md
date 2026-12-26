# Gift Box Packing Policy for Gift Wrap Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing for orders with gift wrapping (gift_wrap: true), ensuring exactly one unit of required items and no extras.

## Possible Strategies
1. Identify required items based on gift_wrap and other attributes.
2. Pack each required item once.
3. Seal the box only when all required items are included and no extras.

## Retrieved Lessons
- **multi-select-gb04-r10**: Decorative ribbon (e) is required when gift_wrap is true. Tasting sample (d) is excluded in similar profiles.
- **multi-select-gb04-r14**: Decorative ribbon (e) is always required with gift_wrap. Other items (a, b) may depend on additional attributes like first_order or birthday, which are false here.
- **multi-select-gb04-r02**: Avoid packing unneeded items like birthday cards (c) when birthday is false. No evidence supports including tea (a) or cookies (b) without first_order being true.

## Execution Checklist
1. Check order attributes: gift_wrap is true, first_order is false, birthday is false, member is false, courier is false.
2. Pack **e (Decorative ribbon)** once (required by gift_wrap).
3. Exclude all other items (a, b, c, d, f, x, y) as no conditions for their inclusion are met.
4. Seal the box after packing exactly one unit of e.

## Cautions
- Do not assume items are required based on names alone (e.g., "birthday card" is not needed when birthday is false).
- Verify that no extra items are packed (e.g., tea, cookies, or tasting samples).
- Ensure exactly one unit of each required item is included (only e is required here).

Current observations and environment feedback always override this skill.