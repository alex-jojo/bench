# Gift Box Packing for Base Profile (No Active Flags)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items required by the fixed packing policy when no order attributes (birthday, gift_wrap, first_order, member, courier) are active.

## Possible Strategies
Evaluate each shelf item against the packing policy rules, which may require items based on up to two attributes. Since no attributes are active, only items that are always required (if any) should be included. Seal the box with no extras.

## Retrieved Lessons
- **multi-select-gb03-r13**: Conditional inclusion logic for items like birthday cards/ribbons (not needed here as attributes are false).
- **multi-select-gb03-r17**: Attribute-based item evaluation patterns (no attributes active, so no conditional inclusions).
- **multi-select-gb03-r12**: Base-item prioritization when no flags are active (implies no default items are required unless explicitly stated).

## Execution Checklist
1. Confirm all order attributes (birthday, gift_wrap, first_order, member, courier) are false.
2. Evaluate each shelf item against the packing policy:
   - No items are required when all attributes are false (per policy and retrieved skill patterns).
3. Ensure the box contains no items (since no requirements are met).
4. Call `seal()` to finalize the empty box.

## Cautions
- Assumes no items are required when all attributes are false (policy may vary if explicitly defined).
- If the policy requires default items (e.g., a standard gift box), this skill may fail. Verify policy documentation for such cases.
- Rely on environment feedback if the packing policy includes items regardless of attributes.

Current observations and environment feedback always override this skill.