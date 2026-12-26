# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required based on order attributes (birthday, member, first_order, gift_wrap, courier) and pack exactly one unit of each required item before sealing.

## Possible Strategies
Evaluate each shelf item against the packing policy rules derived from historical records. Pack required items in any order, then seal the box only when all required items are present with no extraneous items.

## Retrieved Lessons
- **multi-select-gb05-r15**: Emphasizes "exactly one unit" requirement and "no active flags" profile handling.
- **multi-select-gb05-r17**: Focuses on "current order" evaluation and "required items" determination.
- **multi-select-gb05-r03**: Highlights "profile-based" item selection and "seal" as final step.

## Execution Checklist
1. **Parse current order attributes**: Confirm all attributes (birthday, member, first_order, gift_wrap, courier) are false.
2. **Evaluate each shelf item**:
   - **a (Tea)**: Required when `first_order` is true (not applicable here).
   - **b (Cookies)**: Required when `first_order` is true (not applicable here).
   - **c (Birthday card)**: Required only when `birthday` is true (not applicable here).
   - **d (Tasting sample)**: Required when `courier` is true (not applicable here).
   - **e (Decorative ribbon)**: No evidence of inclusion or exclusion.
   - **f (Extra cushioning pad)**: No evidence of inclusion or exclusion.
   - **x (Brand sticker)**: Not required when `gift_wrap` is false (applicable here).
   - **y (Coaster)**: No evidence of inclusion or exclusion.
3. **Pack required items**: No items are required under current attributes (all false). Do not pack any items.
4. **Seal the box**: Only when no items are required and the box is empty.

## Cautions
- Do not assume item requirements based on item names (e.g., "Birthday card" ≠ birthday attribute).
- Must strictly follow packing policy even if it contradicts intuitive expectations.
- Sealing must be deferred until all required items are packed (or confirmed as none required).

Current observations and environment feedback always override this skill.