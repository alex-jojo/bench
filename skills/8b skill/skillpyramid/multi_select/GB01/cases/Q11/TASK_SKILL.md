# Gift Box Packing Skill with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes when gift wrapping and courier delivery are required.

## Possible Strategies
1. Use conditional rules to determine required items based on `gift_wrap` and `courier` attributes
2. Pack one unit of each required item
3. Seal the box after confirming all required items are included

## Retrieved Lessons
- **Conditional Item Inclusion**: Items e (Decorative ribbon) and f (Extra cushioning pad) are required when `gift_wrap` and `courier` are true respectively
- **Member Attribute**: While `member` is true, no additional items are required beyond the conditional rules
- **First Order Exclusion**: Since `first_order` is false, items dependent on this attribute are not included

## Execution Checklist
1. **Check Order Attributes**: Confirm `gift_wrap` is true and `courier` is true
2. **Pack Required Items**:
   - Pack `e` (Decorative ribbon) for `gift_wrap` = true
   - Pack `f` (Extra cushioning pad) for `courier` = true
3. **Verify Box Contents**: Ensure only items `e` and `f` are present
4. **Seal the Box**: Call `seal()` when the box contains exactly the required items

## Cautions
- Do not include items not specified by the conditional rules
- Verify the box contains no extra items
- Ensure the seal is called only after confirming all required items are present
- This skill assumes the conditional rules are strictly applied based on the given attributes

Current observations and environment feedback always override this skill.