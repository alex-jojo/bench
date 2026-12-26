# Gift Box Profile Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to conditional rules involving membership, first orders, and birthday attributes, with reusable first-order item inclusion logic.

## Possible Strategies
1. Use conditional-first-order-items skill to include Tea, Cookies, and Tasting Sample when first_order: true
2. Add Birthday card when birthday: true
3. Include Brand sticker when member: true
4. Seal only when all required items are packed with no extras

## Retrieved Lessons
- conditional-first-order-items: Includes Tea (a), Cookies (b), and Tasting Sample (d) when first_order: true
- multi-select-gb06-r13: Evaluates items against up to two attributes for inclusion
- multi-select-gb06-r18: Links birthday to Birthday card (c) and member status to Brand sticker (x)

## Execution Checklist
1. Confirm first_order: true in order attributes
2. Pack a (Tea), b (Cookies), and d (Tasting sample) using pack() calls
3. Check birthday: true and add c (Birthday card) if applicable
4. Verify member: true and include x (Brand sticker) if applicable
5. Ensure no other items are packed beyond required conditions
6. Seal the box only when exactly one unit of each required item is present

## Cautions
- Do not assume item necessity based on name matches; strictly follow policy rules
- Verify no extra copies are added beyond one unit per required item
- Ensure sealing occurs only after all required items are packed
- Do not include items like e (Decorative ribbon) or f (Extra cushioning pad) unless explicitly required by order attributes

Current observations and environment feedback always override this skill.