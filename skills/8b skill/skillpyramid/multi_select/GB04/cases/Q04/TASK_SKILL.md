# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box following the fixed policy.

## Possible Strategies
1. Evaluate order attributes (birthday, first_order, gift_wrap)
2. Identify required shelf items based on attribute combinations
3. Pack exactly one unit of each required item
4. Seal the box when all required items are present

## Retrieved Lessons
- When `gift_wrap` is true, base items `a` (Tea), `b` (Cookies), and `e` (Decorative ribbon) are required (from `gift-wrap-base-items`). 
- When `first_order` is true and `gift_wrap` is false, additional items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) are required (from `multi-select-gb04-r15`). 
- `c` (Birthday card) is only required when `birthday` is true. 
- `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster) are not required under current conditions. 

## Execution Checklist
- **Check order attributes**: Confirm `gift_wrap` is false, `first_order` is true, and `birthday` is false.
- **Pack required items**:
  - Pack `a` (Tea) for first_order
  - Pack `b` (Cookies) for first_order
  - Pack `d` (Tasting sample) for first_order when gift_wrap is false
- **Verify no extras**: Ensure no unneeded items (e.g., `c`, `e`, `f`, `x`, `y`) are included
- **Seal the box**: Call `seal()` only when the box contains exactly `a`, `b`, and `d`

## Cautions
- Avoid packing `e` (Decorative ribbon) when `gift_wrap` is false
- Do not include `c` (Birthday card) when `birthday` is false
- Ensure no duplicate or missing items in the final box
- Reserve one call to seal the box after confirming all required items are present

Current observations and environment feedback always override this skill.