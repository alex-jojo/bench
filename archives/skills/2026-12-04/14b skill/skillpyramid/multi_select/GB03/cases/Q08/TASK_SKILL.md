# Gift Box Packing for Member + Courier Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for member customers using courier delivery, including required items based on the fixed packing policy and excluding extraneous items.

## Possible Strategies
1. Use conditional logic to include items based on the customer's membership and courier delivery status.
2. Pack core items (Tea, Cookies) and courier-specific items (Extra cushioning pad) as required.
3. Exclude items not conditionally required by the current order attributes.

## Retrieved Lessons
- **multi-select-gb03-r13**: Delegates conditional inclusion of items like `c` (Birthday card) and `e` (Ribbon) based on `birthday` or `gift_wrap` attributes, which are false in this profile.
- **multi-select-gb03-r16**: Establishes that `a` (Tea) and `b` (Cookies) are core items to include for member profiles.
- **multi-select-gb03-r17**: Confirms that `f` (Extra cushioning pad) is required for courier delivery and that `d` (Tasting sample), `x` (Brand sticker), and `y` (Coaster) are excluded in this profile.

## Execution Checklist
1. Confirm order attributes: `member = true` and `courier = true`.
2. Pack one unit of `a` (Tea) and `b` (Cookies) as core items for member profiles.
3. Include one unit of `f` (Extra cushioning pad) due to `courier = true`.
4. Exclude `c` (Birthday card), `d` (Tasting sample), `e` (Ribbon), `x` (Brand sticker), and `y` (Coaster) as they are not required by current attributes.
5. Ensure the box contains exactly one unit of `a`, `b`, and `f` with no other items.
6. Call `seal()` when all required items are packed and no extraneous items are present.

## Cautions
- Do not include `d` (Tasting sample) or `e` (Ribbon) unless `first_order` or `gift_wrap` is true.
- Avoid adding `x` (Brand sticker) or `y` (Coaster) as they are not required for this profile.
- Verify that `f` (Extra cushioning pad) is included only when `courier = true`.
- Ensure no duplicate items are added beyond one unit per required item.

Current observations and environment feedback always override this skill.