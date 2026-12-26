# Gift Box Packing Policy with Conditional Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with dynamic attribute conditions (birthday, member, first_order, gift_wrap, courier) using profile-specific and shared conditional logic.

## Possible Strategies
1. Use profile-specific rules for items a, b, d, x, y based on first_order, gift_wrap, and member attributes
2. Use shared conditional logic for standard gift items c, e, f based on birthday, gift_wrap, and courier attributes
3. Verify all packed items match attribute-triggered requirements

## Retrieved Lessons
- conditional-gift-item-inclusion: Standard gift items (c, e, f) are included if:
  - c (Birthday card) when birthday=true
  - e (Decorative ribbon) when gift_wrap=true
  - f (Extra cushioning pad) when courier=true
- multi-select-gb05-r01: Profile-specific items (a, b, d, x, y) are included if:
  - a (Tea) and b (Cookies) when first_order=true and gift_wrap=true
  - d (Tasting sample) when first_order=true
  - x (Brand sticker) when member=true
  - y (Coaster) when gift_wrap=true

## Execution Checklist
1. Pack one unit each of:
   - a (Tea) and b (Cookies) [first_order=true and gift_wrap=true]
   - d (Tasting sample) [first_order=true]
   - x (Brand sticker) [member=true]
   - y (Coaster) [gift_wrap=true]
2. Use conditional-gift-item-inclusion logic to pack:
   - c (Birthday card) [birthday=true]
   - e (Decorative ribbon) [gift_wrap=true]
   - f (Extra cushioning pad) [courier=true]
3. Verify no items are packed that do not match attribute conditions
4. Seal the box when all required items are included exactly once

## Cautions
- Do not pack items unless explicitly required by attribute conditions
- Verify all five attributes (birthday, member, first_order, gift_wrap, courier) for item eligibility
- Avoid including/excluding items based on assumptions not explicitly stated in the rules
- Ensure no duplicate items are packed (each required item must be included exactly once)

Current observations and environment feedback always override this skill.