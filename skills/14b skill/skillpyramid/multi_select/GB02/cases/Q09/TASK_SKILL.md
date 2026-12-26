# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing based on order attributes (birthday, member, first_order, gift_wrap, courier) and shelf item rules.

## Possible Strategies
1. Evaluate each shelf item against order attributes using evidence from historical attempts.
2. Pack exactly one unit of each required item based on attribute conditions.
3. Seal the box only when all required items are present and no extraneous items are included.

## Retrieved Lessons
- **multi-select-gb02-r10**: Confirms a (Tea) and b (Cookies) are required when first_order is true, and f (Extra cushioning pad) is required when courier is true. Y (Coaster) is never required.
- **multi-select-gb02-r06**: Reinforces that a, b, and f are required under similar conditions, while x (Brand sticker) is unneeded.
- **multi-select-gb02-r12**: Validates that first_order triggers a and b, and courier triggers f. Y is explicitly excluded.

## Execution Checklist
1. Check if `first_order` is true → pack **a (Tea)** and **b (Cookies)**.
2. Check if `courier` is true → pack **f (Extra cushioning pad)**.
3. Do **not** pack **y (Coaster)** under any conditions.
4. Avoid packing **c (Birthday card), d (Tasting sample), e (Decorative ribbon), x (Brand sticker)** unless explicit evidence confirms their inclusion for this profile.
5. Seal the box only when it contains **a, b, f** and no other items.

## Cautions
- Do not assume item inclusion based on attribute names (e.g., "Birthday card" for `birthday`).
- The policy may have non-intuitive rules (e.g., `gift_wrap` does not explicitly trigger any items in available evidence).
- Including unconfirmed items (e.g., y, x) will cause task failure even if other requirements are met.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.