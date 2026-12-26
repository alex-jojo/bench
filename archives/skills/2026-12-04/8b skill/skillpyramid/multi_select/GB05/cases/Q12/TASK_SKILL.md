# Gift Box Packing Based on Conditional Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply attribute-driven item inclusion logic to pack exactly one unit of each required shelf item for an order with `birthday`: true, `courier`: true, `first_order`: true.

## Possible Strategies
1. **Identify required items** based on the combination of `birthday`, `courier`, and `first_order` attributes.
2. **Pack exactly one unit** of each required item using the `pack(item)` tool.
3. **Seal the box** with `seal()` after confirming no unneeded items are included.

## Retrieved Lessons
- **Birthday requirement**: Item `c` (Birthday card) and `e` (Decorative ribbon) are required when `birthday` is true (from `gift-box-packing-rules`).
- **Courier requirement**: Items `d` (Tasting sample) and `f` (Extra cushioning pad) are always included for `courier` = true (from `gift-box-packing-policy-for-courier`).
- **First order requirement**: Item `b` (Cookies) is required when `first_order` is true (from `multi-select-gb05-r15`).
- **Exclusions**: Items `x` (Brand sticker) and `y` (Coaster) are excluded based on profile-specific rules (from `multi-select-gb05-r15` and `gift-box-packing-profile-06`).

## Execution Checklist
1. **Check order attributes**: Confirm `birthday`, `courier`, and `first_order` are true.
2. **Pack required items**:
   - `b` (Cookies) for `first_order` = true
   - `c` (Birthday card) for `birthday` = true
   - `d` (Tasting sample) for `courier` = true
   - `e` (Decorative ribbon) for `birthday` = true
   - `f` (Extra cushioning pad) for `courier` = true
3. **Avoid packing**:
   - `x` (Brand sticker) due to profile-specific exclusion
   - `y` (Coaster) as it is never required for `gift_wrap` = false
4. **Seal the box** only after confirming the box contains exactly `b`, `c`, `d`, `e`, and `f` with no extras or omissions.

## Cautions
- **Do not include** items outside the required list (e.g., `a`, `x`, `y`).
- **Verify exclusions** for `x` and `y` based on profile-specific rules.
- **Reserve one call** to seal the box after all required items are packed.
Current observations and environment feedback always override this skill.