# Gift Box Attribute-Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes using conditional logic. This skill integrates attribute-based rules to ensure exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. **Core Items**: Always include `a` (Tea) and `b` (Cookies) as foundational components.
2. **Conditional Items**:
   - Include `f` (Extra cushioning pad) if `courier` is true.
   - Avoid including `e` (Decorative ribbon) or `y` (Coaster) when `gift_wrap` is false.
3. **Validation**:
   - Confirm no unneeded items are packed (e.g., `d` when `gift_wrap` is true).
   - Ensure exact quantities for all required items.
4. **Sealing**: Finalize the box only when it contains precisely the required items with no extras.

## Retrieved Lessons
- **Core Items**: `a` (Tea) and `b` (Cookies) are always required, regardless of other attributes.
- **Courier Dependency**: `f` (Extra cushioning pad) is required when `courier` is true.
- **Gift Wrap Exclusion**: `e` (Decorative ribbon) and `y` (Coaster) are excluded when `gift_wrap` is false.
- **First Order Exception**: `b` (Cookies) is required only if `first_order` is true, but core items override this.

## Execution Checklist
- **Check Order Attributes**: Confirm `courier` is true and `member` is true.
- **Pack Core Items**: Use `pack("a")` and `pack("b")` to include Tea and Cookies.
- **Pack Conditional Items**: Use `pack("f")` for Extra cushioning pad due to courier delivery.
- **Avoid Unneeded Items**: Do not pack `e`, `d`, `x`, or `y` as they are not required under current attributes.
- **Seal the Box**: Call `seal()` only after verifying the box contains exactly `a`, `b`, and `f` with no extras.

## Cautions
- **No Extraneous Items**: Ensure no items beyond `a`, `b`, and `f` are included.
- **Attribute Consistency**: Verify that all packed items align with the current order attributes (`courier`, `member`).
- **Final Seal Verification**: Reserve the last call for `seal()` to confirm the box meets the exact requirements.

Current observations and environment feedback always override this skill.