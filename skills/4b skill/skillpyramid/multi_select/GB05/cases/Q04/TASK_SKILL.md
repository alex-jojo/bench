# Gift Packing Based on First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order purchase based on order attributes and fixed packing policy.

## Possible Strategies
1. **Evaluate Order Attributes**: Check the truth values of `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.
2. **Identify Required Items**: Use attribute-specific rules to determine which shelf items are required.
3. **Pack Items**: Add one unit of each required item to the box.
4. **Seal Box**: Only after confirming the box contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **Attribute-Driven Packing**: Required items are determined by order attributes (e.g., `first_order` true → pack `a` and `b`).
- **Fixed Policy**: Items are required based on attributes, not names. No extra items are included unless dictated by attributes.
- **First Order Specifics**: When `first_order` is true, `a` (Tea) and `b` (Cookies) are required.

## Execution Checklist
- **Check Attributes**: Confirm `first_order` is true (current profile: true).
- **Pack Required Items**: 
  - `a` (Tea) is required when `first_order` is true.
  - `b` (Cookies) is required when `first_order` is true.
- **Seal Box**: Only after confirming the box contains exactly one unit of `a` and `b` and no other items.

## Cautions
- **Attribute-First Logic**: Packing decisions are strictly based on attribute values, not names.
- **Exact Matching**: The box must contain exactly one unit of each required item, no more or less.
- **No Overriding Rules**: Lower-level skills must delegate to this abstract skill without adding unobserved conditions.
- **Current Profile**: `first_order` is true, so `a` and `b` are required. Other attributes (`birthday`, `member`, `gift_wrap`, `courier`) are false, so no other items are required.

Current observations and environment feedback always override this skill.