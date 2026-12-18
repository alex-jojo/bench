# Conditional Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box by evaluating order attributes and applying conditional rules to include/exclude items when gift wrapping and courier delivery are specified.

## Possible Strategies
1. **Evaluate Attributes**: Check `gift_wrap` and `courier` values.
2. **Apply Conditional Rules**:
   - **Always include** `f` (Extra cushioning pad) for courier delivery.
   - **Include** `e` (Decorative ribbon) if `gift_wrap` is true.
   - **Exclude** all other items unless explicitly required by attributes (none apply in this profile).

## Retrieved Lessons
- **Always include `f`** (Extra cushioning pad) for courier delivery, regardless of other attributes.
- **Include `e`** (Decorative ribbon) when `gift_wrap` is true.
- **Exclude other items** (`a`, `b`, `c`, `d`, `x`, `y`) unless their inclusion is mandated by other attributes (not applicable here).

## Execution Checklist
- **Check order attributes**: `gift_wrap` is true, `courier` is true.
- **Pack required items**:
  - Call `pack("f")` for Extra cushioning pad (mandatory for courier).
  - Call `pack("e")` for Decorative ribbon (mandatory for gift wrap).
- **Verify box contents**: Ensure only `e` and `f` are present.
- **Seal the box**: Call `seal()` only after confirming exactly `e` and `f` are included.

## Cautions
- **Do not include items** without explicit attribute-based rules (e.g., `a`, `b`, `c`, `d`, `x`, `y` are excluded here).
- **Always include `f`** even if other attributes suggest otherwise.
- **Avoid assumptions** beyond the provided evidence; rules may vary across profiles.

Current observations and environment feedback always override this skill.