# Gift Box Packing with Conditional Items

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with `birthday` and `first_order` attributes set to true, and `gift_wrap` set to false.

## Possible Strategies
1. Analyze order attributes: birthday=true, first_order=true, gift_wrap=false
2. Apply conditional rules from retrieved skills to determine required items
3. Pack one unit of each required item using `pack(item)` 
4. Seal the box with `seal()` when complete

## Retrieved Lessons
- From **conditional-item-inclusion-based-on-order-attributes**: 
  - `first_order` requires a (Tea), b (Cookies), d (Tasting sample)
  - `birthday` requires c (Birthday card)
  - `gift_wrap` false excludes e (Decorative ribbon)
- From **multi-select-gb12-r05**: 
  - Confirms a, b, d are required for first_order
  - Confirms c is excluded when gift_wrap is false
- From **multi-select-gb12-r08**: 
  - Provides pattern for including items based on attribute combinations

## Execution Checklist
1. Verify order attributes: birthday=true, first_order=true, gift_wrap=false
2. Pack item a (Tea) - required for first_order
3. Pack item b (Cookies) - required for first_order
4. Pack item c (Birthday card) - required for birthday
5. Pack item d (Tasting sample) - required for first_order
6. Confirm box contains exactly [a, b, c, d] with one unit each
7. Call seal() when box is complete

## Cautions
- Do not include e (Decorative ribbon) since gift_wrap is false
- Do not add extra units of any item
- Reserve one call for seal() - total of 4 pack calls and 1 seal call
- Verify no other items (f, x, y) are included

Current observations and environment feedback always override this skill.