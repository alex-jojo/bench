# Gift Box Packing for First Order Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order customer and seal the box based on order attributes.

## Possible Strategies
1. **Identify required items** using attribute-based rules:
   - **Item 'a' (Tea)**: Required if `first_order` is true (from conditional inclusion logic).
   - **Item 'd' (Tasting sample)**: Mandatory for first-order customers (explicit rule).
   - **Item 'x' (Brand sticker)**: Required for first-order customers (from historical evidence).
2. **Avoid unnecessary items** like 'e' (Decorative ribbon) when `gift_wrap` is false.
3. **Seal the box** only after confirming all required items are included and no extras are present.

## Retrieved Lessons
- **Conditional inclusion logic** (from `conditional-item-inclusion-based-on-attributes`) confirms 'a' is required for `first_order` = true.
- **Explicit first-order rule** (from `multi-select-gb04-r09`) mandates 'd' for all first-order profiles.
- **Historical evidence** (from `multi-select-gb04-r10`) shows 'x' is required when `first_order` = true, regardless of other attributes.

## Execution Checklist
- **Check order attributes**: Confirm `first_order` = true, `gift_wrap` = false, and other attributes.
- **Pack required items**:
  - Use `pack("a")` for Tea (required by `first_order`).
  - Use `pack("d")` for Tasting sample (mandatory for first-order).
  - Use `pack("x")` for Brand sticker (required for first-order).
- **Verify box contents**: Ensure only 'a', 'd', and 'x' are present (no extras, no omissions).
- **Seal the box**: Call `seal()` after confirming the box meets the criteria.

## Cautions
- **Attribute conflicts**: If multiple attributes apply (e.g., `member` = true), re-evaluate item inclusion rules.
- **No gift wrapping**: Items dependent on `gift_wrap` (like 'e') are excluded when `gift_wrap` = false.
- **Profile-specific rules**: This skill applies only to `first_order` = true; other profiles require separate analysis.

Current observations and environment feedback always override this skill.