# Gift Box Packing by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes using conditional logic. This skill integrates attribute-based rules to ensure exact item inclusion while avoiding unneeded items.

## Possible Strategies
1. **Core Items**: Always include `a` (Tea) and `b` (Cookies) as foundational components.
2. **Conditional Items**:
   - Include `d` (Tasting sample) if `first_order` is true.
   - Include `f` (Extra cushioning pad) if `courier` is true.
3. **Validation**: Ensure no unneeded items are packed (e.g., `y` (Coaster) is excluded unless confirmed).
4. **Sealing**: Finalize the box only when it contains precisely the required items with no extras.

## Retrieved Lessons
- **Core Items**: `a` (Tea) and `b` (Cookies) are always required, regardless of other attributes.
- **Conditional Rules**:
  - `d` (Tasting sample) is required for `first_order` = true.
  - `f` (Extra cushioning pad) is required for `courier` = true.
- **Exclusions**: Avoid packing `y` (Coaster) unless explicitly confirmed by additional attributes.

## Execution Checklist
- **Check Order Attributes**: Confirm `courier` = true and `first_order` = true.
- **Pack Core Items**: Execute `pack("a")` and `pack("b")`.
- **Pack Conditional Items**: Execute `pack("d")` (for first_order) and `pack("f")` (for courier).
- **Verify Box Contents**: Ensure the box contains exactly `a`, `b`, `d`, and `f` with no extras.
- **Seal the Box**: Call `seal()` when all required items are included and no unneeded items are present.

## Cautions
- **Attribute Conflicts**: Ensure no item is included based on unsupported attribute combinations.
- **Unresolved Items**: `y` (Coaster) may be unneeded; avoid packing unless confirmed.
- **Exact Quantities**: Only one unit of each required item should be packed. Do not add extras.

Current observations and environment feedback always override this skill.