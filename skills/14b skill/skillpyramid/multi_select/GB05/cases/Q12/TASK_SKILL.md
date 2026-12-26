# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing with conditional item selection based on order attributes (birthday, first_order, courier)

## Possible Strategies
1. Evaluate each shelf item against order attributes to determine inclusion
2. Pack each required item exactly once
3. Seal the box when all required items are included

## Retrieved Lessons
- multi-select-gb05-r15: Emphasizes exact unit counts and attribute-based inclusion
- multi-select-gb05-r17: Focuses on birthday, courier, and first_order profile evaluation
- multi-select-gb05-r03: Highlights conditional packing based on order profile

## Execution Checklist
1. Check order attributes: birthday=true, first_order=true, courier=true
2. Evaluate each shelf item against packing policy:
   - **a (Tea)**: Required when first_order=true (confirmed by multiple profiles)
   - **b (Cookies)**: Required when first_order=true (confirmed by multiple profiles)
   - **c (Birthday card)**: Required when birthday=true (confirmed by R12 and R15)
   - **d (Tasting sample)**: Required when courier=true (confirmed by R15 and R10)
   - **f (Extra cushioning pad)**: Required when courier=true (suggested by R10 and R08)
   - **x (Brand sticker)**: Not required when gift_wrap=false (confirmed by R15)
   - **e (Decorative ribbon)**: Not required when gift_wrap=false (confirmed by R10)
   - **y (Coaster)**: No evidence of requirement under current attributes
3. Pack each required item exactly once using pack(item)
4. Seal the box when all required items are included using seal()

## Cautions
- Do not assume item requirement based on name matching attributes
- Verify each item against policy rules (max 2 attribute dependencies)
- Ensure no extra copies are added beyond required units
- Current observations and environment feedback always override this skill