# Gift Box Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to the store's fixed packing policy for orders where the customer is a member (member: true) and gift wrapping is requested (gift_wrap: true).

## Possible Strategies
1. Pack **Tea (a)** as required for non-first-time members (first_order: false).
2. Pack **Cookies (b)** as required for store members (member: true).
3. Pack **Decorative ribbon (e)** as required for gift wrapping (gift_wrap: true).
4. Exclude **Birthday card (c)** since birthday is false.
5. Exclude other items (d, f, x, y) as no policy rules apply to them under these attributes.

## Retrieved Lessons
- From *multi-select-gb04-r08*: Gift wrapping (gift_wrap: true) requires decorative ribbon (e).
- From *multi-select-gb04-r02*: Non-first-time members (first_order: false) require Tea (a), and members (member: true) require Cookies (b).
- From *multi-select-gb04-r15*: Attribute-based evaluation confirms that only a, b, and e are required under these conditions.

## Execution Checklist
1. Confirm order attributes: member: true, gift_wrap: true, birthday: false, first_order: false, courier: false.
2. Pack **a (Tea)** once (required for non-first-time members).
3. Pack **b (Cookies)** once (required for members).
4. Pack **e (Decorative ribbon)** once (required for gift wrapping).
5. Ensure no other items (c, d, f, x, y) are packed.
6. Call `seal()` when all required items are included and no extraneous items are present.

## Cautions
- Do not include **c (Birthday card)** since birthday is false.
- Do not include **f (Extra cushioning pad)** or **y (Coaster)** as courier is false and no policy rules apply.
- Verify that the box contains exactly one unit of each required item (a, b, e) and no others before sealing.

Current observations and environment feedback always override this skill.