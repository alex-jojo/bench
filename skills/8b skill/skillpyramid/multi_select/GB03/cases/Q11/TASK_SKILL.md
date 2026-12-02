# Gift Box Attribute-Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes using conditional logic. This skill integrates attribute-based rules from historical data to ensure precise packing.

## Possible Strategies
1. **Core Items**: Always include `a` (Tea) and `b` (Cookies) as foundational components.
2. **Gift Wrap Requirements**: When `gift_wrap` is true, add `d` (Tasting sample) and `f` (Extra cushioning pad).
3. **Courier Requirements**: When `courier` is true, include `f` (Extra cushioning pad).
4. **Member Benefits**: When `member` is true, ensure `a` (Tea) is included (already covered by core items).
5. **Sealing**: Finalize the box only when it contains precisely the required items with no extras.

## Retrieved Lessons
- **Core Items**: `a` and `b` are always required (from attribute-driven-item-inclusion).
- **Gift Wrap**: Requires `d` and `f` (from multi-select-gb03-r08 and r11).
- **Courier**: Requires `f` (from multi-select-gb03-r09).
- **Member**: Confirms `a` is required (already included).

## Execution Checklist
- **Check Order Attributes**: Confirm `gift_wrap`, `courier`, and `member` are true.
- **Pack Core Items**: Use `pack("a")` and `pack("b")`.
- **Add Gift Wrap Items**: Use `pack("d")` and `pack("f")` for `gift_wrap` and `courier`.
- **Verify Quantities**: Ensure exactly one unit of each required item.
- **Seal Box**: Call `seal()` after confirming all required items are included.

## Cautions
- **Avoid Extras**: Do not include items like `e` (Decorative ribbon) unless explicitly required by attributes.
- **Attribute Conflicts**: Resolve overlaps (e.g., `f` is required by both `gift_wrap` and `courier`).
- **Profile Specificity**: This strategy applies only to the current profile (`gift_wrap`, `courier`, `member` = true). Adjust for other profiles with additional data.

Current observations and environment feedback always override this skill.