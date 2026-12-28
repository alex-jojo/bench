# Gift Box Packing with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items based on the gift wrap attribute and seal the box when complete.

## Possible Strategies
Evaluate shelf items against the gift_wrap attribute (true in this case) to determine required items. Pack each required item once, then seal the box.

## Retrieved Lessons
- **Gift Wrap Requirement**: When `gift_wrap` is true, the decorative ribbon (e) is required.
- **Fixed Packing Rules**: Items are required based on attribute combinations, not item names.
- **Sealing Conditions**: Seal only when the box contains exactly one unit of each required item and no others.

## Execution Checklist
1. **Check Attributes**: Confirm `gift_wrap` is true (current case).
2. **Identify Required Items**: Based on `gift_wrap` being true, the decorative ribbon (e) is required.
3. **Pack Items**: Use `pack('e')` to add one unit of the required item.
4. **Seal Box**: Call `seal()` after confirming the box contains exactly one unit of the required item and no extras.

## Cautions
- Ensure no extra items are packed. Only pack items required by the gift_wrap attribute.
- Current environment feedback always overrides this skill.
- Verify that the sealed box matches the required item counts and no unneeded items are present.