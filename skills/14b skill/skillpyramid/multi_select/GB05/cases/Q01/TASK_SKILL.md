# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items for orders based on conditional rules tied to order attributes (birthday, member, first_order, gift_wrap, courier) and pack exactly one unit of each required item.

## Possible Strategies
1. Parse order attributes to identify which conditional rules apply
2. Evaluate each shelf item against the conditional inclusion rules from retrieved skills
3. Pack one unit of each item that meets the conditions
4. Seal the box only when all required items are packed with no extras

## Retrieved Lessons
- **multi-select-gb05-r05** provides reusable logic for conditional inclusion of standard gift items (c, e, f) based on birthday, gift_wrap, and courier flags
- **multi-select-gb05-r15** shows that items a, b, d are conditionally required for specific profile combinations (first_order, member, birthday)
- **multi-select-gb05-r01** establishes the principle of exactly one unit per required item and explicit inclusion/exclusion rules

## Execution Checklist
1. Confirm order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false
2. Evaluate item requirements:
   - **a (Tea)**: Only required if first_order and gift_wrap are true (both false)
   - **b (Cookies)**: Required if first_order and gift_wrap are true (both false)
   - **c (Birthday card)**: Required only if birthday is true (false)
   - **d (Tasting sample)**: Required only if first_order is true (false)
   - **e (Ribbon)**: Required only if gift_wrap is true (false)
   - **f (Cushioning)**: Required only if courier is true (false)
   - **x (Sticker)**: Required only if member is true (false)
   - **y (Coaster)**: Required only if gift_wrap is true (false)
3. Since no attributes are true, no items are required
4. Seal the box with no items (empty box) as no required items exist under current conditions

## Cautions
- No active flags may imply no required items, but this depends on environment-specific defaults not provided in context
- Must avoid adding items that depend on unmet attributes (e.g., birthday card without birthday flag)
- If environment expects default items when no flags are active, this logic would need adjustment

Current observations and environment feedback always override this skill.