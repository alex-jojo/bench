# Conditional Gift Packing Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for gift wrapping based on order attributes and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Evaluate order attributes: `gift_wrap` is true, so apply gift wrapping-specific rules.
2. Include decorative ribbon (`e`) and extra cushioning pad (`f`) as standard gift wrapping items.
3. Exclude items tied to other attributes (birthday, courier, etc.) since they are false.
4. Verify no additional items are packed beyond those explicitly required by gift wrapping conditions.

## Retrieved Lessons
- **conditional-item-packing-based-on-order-attributes**: Use attribute-driven inclusion logic.
- **multi-select-gb05-r18**: Gift wrapping requires items tied to `gift_wrap` = true, even if other attributes are false.
- **multi-select-gb05-r02**: Items like `e` (Decorative ribbon) and `f` (Extra cushioning pad) are standard for gift wrapping.

## Execution Checklist
- **Check Order Attributes**: Confirm `gift_wrap` is true.
- **Pack Required Items**:
  - `e` (Decorative ribbon) - Required for gift wrapping.
  - `f` (Extra cushioning pad) - Required for gift wrapping.
- **Verify Quantity**: Ensure exactly one unit of each required item.
- **Seal Box**: Call `seal()` only when the box contains exactly the required items with no extras.

## Cautions
- Do not include items not explicitly tied to `gift_wrap` conditions.
- Avoid adding items like `c` (Birthday card) or `d` (Tasting sample) if their attributes (birthday, member) are false.
- Reserve one call to seal the box after confirming all required items are packed.

Current observations and environment feedback always override this skill.