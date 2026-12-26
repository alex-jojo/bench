# Gift Box Attribute-Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes using conditional logic. This skill delegates specific attribute-based rules to multi-select-gb03-r01 while maintaining the core framework.

## Possible Strategies
1. **Core Items**: Always include a (Tea) and b (Cookies) as foundational components.
2. **Gift Wrap Requirements**: When gift_wrap is true, add e (Decorative ribbon) and f (Extra cushioning pad).
3. **Member Requirements**: When member is true, ensure a (Tea) is included (already covered by gift_wrap).
4. **Sealing**: Finalize the box only when it contains precisely the required items with no extras.

## Retrieved Lessons
- **Gift Wrap Rule**: When gift_wrap is true, pack a, b, e, and f (from multi-select-gb03-r08 and r09).
- **Member Rule**: When member is true, a (Tea) is required (already covered by gift_wrap).
- **Courier Rule**: When courier is true, f is required, but this is not applicable here.
- **Birthday Rule**: When birthday is true, c is required, but this is not applicable here.

## Execution Checklist
- **Check Order Attributes**: Confirm gift_wrap and member are true.
- **Pack Required Items**: 
  - Pack a (Tea) for gift_wrap and member.
  - Pack b (Cookies) for gift_wrap.
  - Pack e (Decorative ribbon) for gift_wrap.
  - Pack f (Extra cushioning pad) for gift_wrap.
- **Validate Box**: Ensure no unneeded items are included (e.g., d, x, y).
- **Seal Box**: Call seal() only when the box contains exactly a, b, e, and f.

## Cautions
- **Avoid Extra Items**: Do not pack d, x, or y as they are not required for the current profile.
- **Attribute Conflicts**: Ensure no item is required by more than two attributes (e.g., a is required by both gift_wrap and member).
- **Sealing Condition**: Only seal when the box contains exactly the required items with no extras.

Current observations and environment feedback always override this skill.