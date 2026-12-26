# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift boxes based on order attributes (birthday, member, courier).

## Possible Strategies
1. Parse order attributes (birthday=true, member=true, courier=true, first_order=false, gift_wrap=false)
2. Evaluate each shelf item against profile-specific rules:
   - Tea (a) and Cookies (b) are required when member=true
   - Birthday card (c) is required when birthday=true
   - Tasting sample (d) is required when courier=true
   - Brand sticker (x) is excluded when gift_wrap=false
3. Pack exactly one unit of each required item
4. Seal the box when all requirements are met

## Retrieved Lessons
- From multi-select-gb05-r15: Exact unit counts are critical. Tasting sample (d) is required for courier delivery.
- From multi-select-gb05-r17: Member status triggers Tea (a) and Cookies (b) inclusion. Birthday card (c) is excluded when birthday=false.
- From multi-select-gb05-r12: Birthday=true explicitly requires Birthday card (c).

## Execution Checklist
1. Confirm order attributes: birthday=true, member=true, courier=true
2. Pack required items:
   - a (Tea) - required by member=true
   - b (Cookies) - required by member=true
   - c (Birthday card) - required by birthday=true
   - d (Tasting sample) - required by courier=true
3. Exclude unneeded items:
   - x (Brand sticker) - excluded by gift_wrap=false
4. Verify box contains exactly [a, b, c, d] with no duplicates or omissions
5. Call seal() when requirements are met

## Cautions
- Do not assume item inclusion based on item names (e.g., "Birthday card" ≠ automatic inclusion)
- Verify courier requirements separately from gift wrapping status
- Confirm first_order status for rules that might override member-based requirements
- Single episode data may not fully define policy - rely on attribute-based rules

Current observations and environment feedback always override this skill.