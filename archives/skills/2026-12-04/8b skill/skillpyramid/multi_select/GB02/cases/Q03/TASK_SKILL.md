# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs gift box items based on order attributes (birthday, first_order, member) while following the store's fixed packing policy.

## Possible Strategies
1. Always include Tea (a) and Cookies (b) as base items
2. Add Birthday card (c) when birthday is true
3. Add Tasting sample (d) when first_order is true
4. Add Brand sticker (x) when member is true
5. Seal the box after confirming all required items are included

## Retrieved Lessons
- Always pack Tea (a) and Cookies (b) for all gift boxes (from multi-select-gb02-r04, r06, r09)
- Birthday card (c) is required when birthday is true (from multi-select-gb02-r17)
- Tasting sample (d) is required for first_order (from multi-select-gb02-r04)
- Brand sticker (x) is required for members (from multi-select-gb02-r06)

## Execution Checklist
- Confirm order attributes: birthday=true, first_order=true, member=true
- Pack exactly one unit of each required item:
  - Pack `a` (Tea)
  - Pack `b` (Cookies)
  - Pack `c` (Birthday card) due to birthday=true
  - Pack `d` (Tasting sample) due to first_order=true
  - Pack `x` (Brand sticker) due to member=true
- Call seal() only when the box contains exactly the required items (no extras, no omissions)

## Cautions
- Avoid adding items beyond those explicitly required by attributes
- Verify quantity constraints (exactly one unit of each required item)
- Do not include items like `e` (ribbon) or `f` (cushioning) since gift_wrap=false
- Ensure no unneeded items are included from this skill's execution

Current observations and environment feedback always override this skill.