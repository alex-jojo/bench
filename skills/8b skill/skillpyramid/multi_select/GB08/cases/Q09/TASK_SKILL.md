# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for gift box packing based on order attributes and fixed policy rules, then pack and seal the box.

## Possible Strategies
1. Analyze order attributes: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true.
2. Apply rules from retrieved skills to identify required items:
   - **a (Tea)**: Always required (r10).
   - **c (Birthday card)**: Required if birthday=true (r16, r10).
   - **e (Decorative ribbon)**: Required if gift_wrap=true (r10, r16).
   - **f (Extra cushioning pad)**: Required if birthday=true (r10).
   - **x (Brand sticker)**: Required if member=true (r10).
   - **y (Coaster)**: Required if courier=true (r10).
3. Pack exactly one unit of each required item.
4. Seal the box with no extra items.

## Retrieved Lessons
- **r10**: Tea (a), Birthday card (c), Decorative ribbon (e), Extra cushioning pad (f), Brand sticker (x), and Coaster (y) are required under the current attributes.
- **r16**: Birthday card (c) and Decorative ribbon (e) are required for birthday=true and gift_wrap=true.
- **r20**: Brand sticker (x) and Extra cushioning pad (f) are required for member=true and first_order=true, but gift_wrap=true overrides some rules.

## Execution Checklist
- **Check order attributes**: birthday, courier, first_order, gift_wrap, member are all true.
- **Pack items**: a, c, e, f, x, y (one unit each).
- **Seal box**: Only after confirming exactly the required items are present.

## Cautions
- Avoid packing items not explicitly required by the current attributes.
- Ensure no extra items are included; task success depends on exact matching.
- Adjust for potential conflicts between rules (e.g., gift_wrap=true may override some conditions).

Current observations and environment feedback always override this skill.