# Gift Box Policy (Conditional Attributes)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to conditional rules based on order attributes (birthday, first_order, gift_wrap, member, courier) with exact item inclusion logic.

## Possible Strategies
1. Use conditional-first-order-items to include Tea, Cookies, and Tasting Sample when first_order: true
2. Add Decorative ribbon when gift_wrap: true
3. Include Brand sticker when member: true
4. Seal only when all required items are present with no extras

## Retrieved Lessons
- **conditional-first-order-items**: Includes items a (Tea), b (Cookies), and d (Tasting sample) when first_order: true
- **multi-select-gb06-r13**: Confirms gift_wrap: true requires decorative ribbon (e)
- **multi-select-gb06-r18**: Verifies member: true requires brand sticker (x)
- **multi-select-gb06-r15**: Confirms first_order: true triggers conditional-first-order-items

## Execution Checklist
1. Confirm first_order: true in order attributes
2. Pack items a (Tea), b (Cookies), and d (Tasting sample) using pack()
3. Confirm gift_wrap: true in order attributes
4. Pack item e (Decorative ribbon) using pack()
5. Confirm member: true in order attributes
6. Pack item x (Brand sticker) using pack()
7. Ensure no other items are added (c, f, y not required by current attributes)
8. Call seal() when all required items are present with exactly one unit each

## Cautions
- Do not assume item requirements based on names alone (e.g., "Birthday card" not required here)
- Verify attribute dependencies for each item (e.g., courier: true does not require any specific item)
- Do not add items unless explicitly required by order attributes
- Seal only when all required items are present with no extras

Current observations and environment feedback always override this skill.