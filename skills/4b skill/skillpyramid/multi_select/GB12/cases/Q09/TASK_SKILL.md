# Gift Box Packing Policy for Profile with Birthday, Courier, First Order, Gift Wrap, and Member Status

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of required items based on order attributes: birthday (true), courier (true), first_order (true), gift_wrap (true), and member (true).

## Possible Strategies
1. **Evaluate each shelf item against the five attributes** to determine if it is required.
2. **Pack required items** once each, ensuring no duplicates or extra items.
3. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Attribute-based decision logic** from "gift-box-packing-policy-framework": 
  - `e (Decorative ribbon)` required when `gift_wrap` is true.
  - `x (Brand sticker)` required when `courier` is true.
  - `f (Extra cushioning pad)` required when `first_order` is true.
  - `a (Tea)` and `b (Cookies)` required when `member` is true and `first_order` is true.
  - `c (Birthday card)` required when `birthday` is true.
  - `d (Tasting sample)` required when `courier` is true.
- **Profile-specific adjustments** from "multi-select-gb12-r20": 
  - Ensure `c (Birthday card)` is included when `birthday` is true (conflict resolved by framework rules).

## Execution Checklist
- **Pack `a` (Tea)**: Required by `member` and `first_order` attributes.
- **Pack `b` (Cookies)**: Required by `member` and `first_order` attributes.
- **Pack `c` (Birthday card)**: Required by `birthday` attribute.
- **Pack `d` (Tasting sample)**: Required by `courier` attribute.
- **Pack `e` (Decorative ribbon)**: Required by `gift_wrap` attribute.
- **Pack `f` (Extra cushioning pad)**: Required by `first_order` attribute.
- **Pack `x` (Brand sticker)**: Required by `courier` attribute.
- **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Cautions
- **Ensure no extra items** are packed (e.g., `y (Coaster)` is never required).
- **Verify sealing** occurs only after all required items are packed exactly once.
- **Conflict resolution**: `c (Birthday card)` is required when `birthday` is true, overriding profile-specific exceptions from other skills.
- **Environment feedback**: Current observations and feedback always override this skill.