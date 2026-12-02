# Gift Box Packing for First Order (No Member, No Gift Wrap)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order customer with no store membership and no gift wrap. The box must contain only the required items and no extras.

## Possible Strategies
1. Evaluate each shelf item against the profile attributes (`first_order: true`, `member: false`, `birthday: false`, `gift_wrap: false`, `courier: false`). 
2. Use the policy to determine if each item is required based on up to two attributes. 
3. Pack exactly one unit of each required item. 
4. Seal the box only after confirming the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb03-r20**: Confirms that `a (Tea)` and `d (Tasting sample)` are required for `first_order: true` and `member: false` (no gift wrap). 
- **multi-select-gb03-r16**: States that `a (Tea)` is required when `first_order` is true, and `d (Tasting sample)` is required when `courier` is true. However, in this profile, `courier` is false, so `d` is required due to `first_order` being true.
- **multi-select-gb03-r09**: Indicates that `a (Tea)` is required for `first_order: true` and `d (Tasting sample)` is required for `first_order: true` (even without `courier`).

## Execution Checklist
- **Check** that `first_order` is true (confirmed in the profile). 
- **Pack** `a (Tea)` if `first_order` is true. 
- **Pack** `d (Tasting sample)` if `first_order` is true. 
- **Do not pack** `b (Cookies)` (requires `member: true`), `c (Birthday card)` (requires `birthday: true`), `e (Decorative ribbon)` (requires `gift_wrap: true`), `f (Extra cushioning pad)` (requires `courier: true`), `x (Brand sticker)`, or `y (Coaster)` (no attributes trigger them in this profile). 
- **Seal** the box only after confirming the box contains exactly one unit of `a` and `d` and no other items.

## Cautions
- **Policy Compliance**: Ensure each item is evaluated separately. Only pack items explicitly required by the profile attributes. 
- **No Extra Items**: Do not pack items not required by the profile. 
- **Sealing Timing**: Seal the box only after all required items are packed once. 
- **Environment Feedback**: Current observations and environment feedback always override this skill. 
- **First Order Only**: This skill is specific to `first_order: true` and does not apply to subsequent orders.