# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, first_order, etc.) and seal the box.

## Possible Strategies
1. **Evaluate Order Attributes**: Check the truth values of `birthday`, `first_order`, `gift_wrap`, `courier`, and `member`.
2. **Apply Item Rules**: Use retrieved skills to determine which items are required based on attribute conditions.
3. **Pack Required Items**: Add one unit of each required item to the box.
4. **Seal Box**: Only after confirming the box contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **c (Birthday card)**: Required when `birthday` is true (confirmed in this case).
- **a (Tea), b (Cookies), d (Tasting sample)**: Required when `first_order` is true (confirmed in this case).
- **y (Coaster)**: Required when `courier` is false (confirmed in this case).

## Execution Checklist
- **Check Attributes**: 
  - `birthday` is true → pack `c`.
  - `first_order` is true → pack `a`, `b`, `d`.
  - `courier` is false → pack `y`.
- **Pack Items**: Call `pack("a")`, `pack("b")`, `pack("c")`, `pack("d")`, `pack("y")`.
- **Seal Box**: Call `seal()` only after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- **Attribute-First Logic**: Packing decisions are strictly based on attribute values, not names.
- **Exact Matching**: The box must contain exactly one unit of each required item, no more or less.
- **No Overriding Rules**: Lower-level skills must delegate to this abstract skill without adding unobserved conditions.
- **Current Observations**: Always override any pre-defined rules. For example, `y` is required when `courier` is false, which is the case here.

Current observations and environment feedback always override this skill.