# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with conditional item inclusion based on attributes like birthday, first_order, and member status.

## Possible Strategies
Evaluate order attributes to determine required items using conditional logic. Pack each required item once, then seal the box.

## Retrieved Lessons
- **multi-select-gb06-r19**: Conditional item inclusion based on profile attributes (e.g., Birthday card for `birthday=true`).
- **multi-select-gb06-r15**: Birthday and member-specific item requirements (e.g., first_order triggers Tea and Cookies).
- **multi-select-gb06-r08**: Attribute-based selection of items (e.g., `a` and `b` for first_order, `c` for birthday).

## Execution Checklist
1. **Check Order Attributes**: Confirm `birthday=true`, `first_order=true`, and `member=true` from the order slip.
2. **Identify Required Items**:
   - Include `a` (Tea) and `b` (Cookies) because `first_order=true`.
   - Include `c` (Birthday card) because `birthday=true`.
   - Exclude all other items (`d`, `e`, `f`, `x`, `y`) as they are not required by current attribute rules.
3. **Pack Items**: Use `pack(item)` for each required item (`a`, `b`, `c`) exactly once.
4. **Seal the Box**: Call `seal()` only after all required items are packed and no extraneous items are present.

## Cautions
- Do not include items not explicitly required by the conditional rules (e.g., `d`, `x`, `y`).
- Ensure `seal()` is called only after all required items are packed once.
- Verify attribute values from the order slip to avoid incorrect inclusions (e.g., `gift_wrap=false` excludes `e`).

Current observations and environment feedback always override this skill.