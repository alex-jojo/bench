# Gift Box Packing for Birthday, First Order, and Member Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for orders where the customer has a birthday, is a first-time buyer, and is a store member.

## Possible Strategies
1. Include items required by birthday (e.g., birthday card), first_order (e.g., tasting sample), and member status (e.g., brand sticker).
2. Follow the policy of evaluating each item based on up to two attributes.
3. Ensure exactly one unit of each required item is packed, with no extras or omissions.

## Retrieved Lessons
- **standard-non-birthday-gift-box-packing**: Suggests items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) are standard for non-birthday orders with `first_order` or `member` attributes. However, this profile includes `birthday: true`, so additional items may be required.
- **multi-select-gb11-r04**: Confirms `a`, `b`, and `d` are required when `first_order: true`, regardless of `birthday`. Birthday-specific items like `c` (Birthday card) should also be included.
- **multi-select-gb11-r01**: Indicates `a`, `b`, `d`, and `f` (Extra cushioning) are sometimes required, but `f` is likely only needed for `courier: true` (which is false here).

## Execution Checklist
1. Check order attributes: `birthday: true`, `first_order: true`, `member: true`.
2. Pack **exactly one unit** of the following items:
   - `a` (Tea) – Required for `first_order: true`.
   - `b` (Cookies) – Required for `first_order: true`.
   - `c` (Birthday card) – Required for `birthday: true`.
   - `d` (Tasting sample) – Required for `first_order: true`.
3. Avoid packing:
   - `e` (Decorative ribbon), `f` (Extra cushioning), `x` (Brand sticker), `y` (Coaster) – No evidence they are needed for this profile.
4. Seal the box only when all required items are present and no unneeded items are included.

## Cautions
- Ensure `c` (Birthday card) is included for `birthday: true` – this is critical for task success.
- Avoid including `x` (Brand sticker) even though `member: true` – no evidence it is required here.
- Double-check that `gift_wrap: false` and `courier: false` mean no additional items (e.g., `e` or `f`) are needed.
- If the box contains extra items or is incomplete, sealing will fail despite rewarded steps.

Current observations and environment feedback always override this skill.