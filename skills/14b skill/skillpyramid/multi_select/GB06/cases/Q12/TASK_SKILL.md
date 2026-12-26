# Gift Box Profile Conditional Packer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to conditional rules involving first_order, birthday, and courier attributes, with reusable first-order item inclusion logic.

## Possible Strategies
1. Use conditional-first-order-items skill to include Tea, Cookies, and Tasting Sample when first_order is true
2. Add Birthday card when birthday is true
3. Include Extra cushioning pad when courier is true
4. Seal box only when all required items are included and no extras

## Retrieved Lessons
- **conditional-first-order-items**: Tea (a), Cookies (b), and Tasting Sample (d) are included when first_order is true
- **multi-select-gb06-r13**: Birthday card (c) is required when birthday is true
- **multi-select-gb06-r18**: Extra cushioning pad (f) is conditionally included for courier delivery

## Execution Checklist
1. Confirm first_order is true in order profile
2. Pack items a (Tea), b (Cookies), and d (Tasting sample) using pack() calls
3. Check if birthday is true - if yes, pack item c (Birthday card)
4. Verify courier is true - if yes, pack item f (Extra cushioning pad)
5. Ensure no other items are packed
6. Seal box when exactly one unit of each required item is present

## Cautions
- Do not assume item requirements based on name similarity
- Strictly follow conditional logic from retrieved skills
- Verify attribute states from order profile before including items
- Avoid adding items not explicitly triggered by the 2-attribute rule
- Courier-related item f (Extra cushioning pad) has uncertain requirement status but included based on skill reference

Current observations and environment feedback always override this skill.