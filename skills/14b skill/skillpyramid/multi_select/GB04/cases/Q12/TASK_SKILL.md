# Gift Box Packing for Profile-12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift Box Packing Policy for orders with `first_order: true` and `courier: true`.

## Possible Strategies
Evaluate shelf items against the order attributes using a fixed policy that may require up to two attributes per item. Pack exactly one unit of each required item then seal.

## Retrieved Lessons
- **multi-select-gb04-r10**: Confirmed that `first_order: true` requires items `a (Tea)` and `b (Cookies)`. Also shows that `gift_wrap: true` would require `e (Decorative ribbon)`, but this is not applicable here.
- **multi-select-gb04-r04**: Indicates that `courier: true` requires `f (Extra cushioning pad)`.
- **multi-select-gb04-r02**: Reinforces that `first_order: true` requires `a` and `b`, and `birthday: false` excludes `c (Birthday card)`.

## Execution Checklist
1. Pack `a (Tea)` and `b (Cookies)` because `first_order: true` (confirmed by reward points in R10 and R01).
2. Pack `f (Extra cushioning pad)` because `courier: true` (supported by R04 and R06).
3. Exclude all other items (`c`, `d`, `e`, `x`, `y`) as no evidence supports their inclusion under this profile.
4. Seal the box only when exactly one unit of `a`, `b`, and `f` are in the box with no other items.

## Cautions
- Do not assume item requirements based on name matches (e.g., `birthday` being false excludes `c` even if it seems relevant).
- Avoid adding items not explicitly required by the profile (e.g., `d`, `e`, `x`, `y`).
- If conflicting evidence arises, prioritize rules confirmed by reward points (e.g., `a` and `b` are required when `first_order: true`).

Current observations and environment feedback always override this skill.