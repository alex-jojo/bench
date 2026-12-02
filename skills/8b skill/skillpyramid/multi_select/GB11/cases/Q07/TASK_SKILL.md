# Gift Box Conditional Packing for Courier & Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with courier delivery and gift wrap selected, following conditional item inclusion rules.

## Possible Strategies
1. Apply conditional rules for gift_wrap and courier attributes
2. Pack required items based on attribute combinations
3. Seal the box with exactly the required items

## Retrieved Lessons
- Use conditional-item-inclusion rules for gift_wrap (requires e, x) and courier (requires f)
- Exclude items not specified in the active attribute conditions
- Ensure no extra items are packed

## Execution Checklist
1. **Check Attributes**: Confirm gift_wrap=true and courier=true
2. **Pack Items**:
   - Call `pack('e')` for Decorative ribbon (gift_wrap)
   - Call `pack('x')` for Brand sticker (gift_wrap)
   - Call `pack('f')` for Extra cushioning pad (courier)
3. **Verify Box**:
   - Ensure box contains exactly ['e', 'x', 'f']
   - No additional items present
4. **Seal Box**: Call `seal()` when verification is complete

## Cautions
- Do not add items beyond those specified by active attributes
- Verify attribute interactions before packing
- Reserve final seal call until confirmation

Current observations and environment feedback always override this skill.