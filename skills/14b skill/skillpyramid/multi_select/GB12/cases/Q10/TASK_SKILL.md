# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a gift box containing exactly one unit of each required item based on the order's attributes (birthday, member, courier) and the store's fixed packing policy.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes (birthday, member, courier) to determine inclusion
2. Prioritize conditional inclusions: 
   - Birthday card (item c) when `birthday: true`
   - Cookies (item b) when `member: true`
   - Tasting sample (item d) and Extra cushioning pad (item f) when `courier: true`
3. Ensure no extraneous items are included
4. Seal the box after all required items are packed

## Retrieved Lessons
- **check-birthday-include-c**: Confirm item c (Birthday card) is included when `birthday: true`
- **multi-select-gb12-r08**: Pack item b (Cookies) when `member: true`, and items d/f when `courier: true`
- **multi-select-gb12-r03**: Verify no items are added beyond conditional requirements

## Execution Checklist
1. Check if `birthday: true` - if yes, pack item c (Birthday card)
2. Check if `member: true` - if yes, pack item b (Cookies)
3. Check if `courier: true` - if yes, pack items d (Tasting sample) and f (Extra cushioning pad)
4. Ensure no other items (a, e, x, y) are packed
5. Confirm exactly one unit of each required item is in the box
6. Call `seal()` when all conditions are met

## Cautions
- Never include items a, e, x, or y unless explicitly required by other attributes (not applicable here)
- Avoid adding extra copies of any item
- Use exactly one `seal()` call when all required items are present
- Verify all conditions are met before sealing

Current observations and environment feedback always override this skill.