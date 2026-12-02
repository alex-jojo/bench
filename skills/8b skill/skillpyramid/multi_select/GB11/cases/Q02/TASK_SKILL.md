# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box according to the store's fixed policy.

## Possible Strategies
1. Identify required items using the `birthday` and `first_order` attributes
2. Pack one unit of each required item
3. Seal the box when it contains exactly the required items

## Retrieved Lessons
- **conditional-item-inclusion**: 
  - If `birthday` is true, pack `c` (Birthday card)
  - If `first_order` is true, pack `b` (Cookies) and `d` (Tasting sample)
- **multi-select-gb11-r12**: 
  - If `first_order` is true, pack `a` (Tea) as an additional requirement
- **multi-select-gb11-r03**: 
  - Exclude `y` (Coaster) from the box
  - If `gift_wrap` is true, additionally pack `d` (Tasting sample)

## Execution Checklist
1. **Check Order Attributes**: 
   - `birthday` is true
   - `first_order` is true
   - `gift_wrap` is false
   - `member` is false
   - `courier` is false
2. **Pack Required Items**:
   - Pack `b` (Cookies) - Required for `first_order`
   - Pack `c` (Birthday card) - Required for `birthday`
   - Pack `d` (Tasting sample) - Required for `first_order` and potentially `gift_wrap`
   - Pack `a` (Tea) - Unique requirement for `first_order` (from multi-select-gb11-r12)
3. **Verify No Unneeded Items**:
   - Exclude `y` (Coaster) - Never required
   - Do not pack `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker) - Not required for current attributes
4. **Seal the Box**:
   - Call `seal()` only after confirming the box contains exactly the required items (`a`, `b`, `c`, `d`)

## Cautions
- Ensure items are evaluated against up to two attributes as per policy
- Avoid overpacking by strictly following attribute-based rules
- Verify attribute conditions before packing items
- Do not include items like `y` (Coaster) which are never required
- If `gift_wrap` were true, include `e` (Decorative ribbon) and `x` (Brand sticker), but it is false in this case

Current observations and environment feedback always override this skill.