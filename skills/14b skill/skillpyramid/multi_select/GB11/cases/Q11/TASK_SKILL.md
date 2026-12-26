# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift box packing based on order attributes like `courier`, `gift_wrap`, and `member`.

## Possible Strategies
Use order attributes to determine required items via conditional rules, then pack each once and seal.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Provides a generalized framework for evaluating item inclusion based on order attributes.
- **multi-select-gb11-r09**: Confirms that `e` (Decorative ribbon) is required when `gift_wrap` is true, and `b` (Cookies) may be required when `first_order` is true or `member` is false.
- **multi-select-gb11-r19**: Confirms that `b` (Cookies) and `e` (Decorative ribbon) are required when `gift_wrap` is true.

## Execution Checklist
1. **Evaluate Order Attributes**: Confirm `courier`, `gift_wrap`, `member` values from the order slip.
2. **Apply Conditional Rules**:
   - Include `e` (Decorative ribbon) if `gift_wrap` is true.
   - Include `b` (Cookies) if `gift_wrap` is true.
3. **Avoid Unneeded Items**: Exclude items not explicitly required by the observed conditions (e.g., `x` when `member` is true, `d` when not tied to any attribute).
4. **Seal the Box**: Ensure the box contains exactly one unit of each required item and no others.

## Cautions
- Do not assume item inclusion based on item names alone; strictly follow conditional rules from reference material.
- Verify attribute-item mappings explicitly to avoid including unneeded items like `x` or `d`.
- If uncertain about an item's inclusion, exclude it to avoid task failure.

Current observations and environment feedback always override this skill.