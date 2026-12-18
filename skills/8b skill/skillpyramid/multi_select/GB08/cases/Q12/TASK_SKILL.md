# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift box packing based on order attributes and fixed policy rules, then pack and seal the box.

## Possible Strategies
1. Identify required items using the following rules:
   - **a (Tea)**: Always required (confirmed by multiple trajectories).
   - **b (Cookies)**: Always included (per r16), but may depend on gift_wrap status.
   - **c (Birthday card)**: Required if `birthday` is true (current profile: true).
   - **e (Decorative ribbon)**: Required if `gift_wrap` is true (current profile: true).
   - **f (Extra cushioning pad)**: Required if `birthday` is true (current profile: true).
   - **y (Coaster)**: Required if `courier` is true (current profile: true).
2. Pack exactly one unit of each required item.
3. Seal the box only when all required items are included with no extras.

## Retrieved Lessons
- **a (Tea)**: Always required (r10).
- **b (Cookies)**: Always included (r16), but may conflict with gift_wrap rules (r10).
- **c (Birthday card)**: Required for `birthday=true` (r16).
- **e (Decorative ribbon)**: Required for `gift_wrap=true` (r16).
- **f (Extra cushioning pad)**: Required for `birthday=true` (r10).
- **y (Coaster)**: Required for `courier=true` (r10).

## Execution Checklist
- **Check order attributes**: birthday=true, courier=true, first_order=true, gift_wrap=true.
- **Pack items**: 
  - `a` (Tea) - Always required.
  - `b` (Cookies) - Always included (r16).
  - `c` (Birthday card) - Required for `birthday=true`.
  - `e` (Decorative ribbon) - Required for `gift_wrap=true`.
  - `f` (Extra cushioning pad) - Required for `birthday=true`.
  - `y` (Coaster) - Required for `courier=true`.
- **Verify quantities**: Ensure exactly one unit of each required item.
- **Seal the box**: Call `seal()` after confirming all required items are included.

## Cautions
- **Attribute conflicts**: Ensure rules from different skills (e.g., r10 vs. r16) are reconciled.
- **No extras**: Avoid adding items beyond policy requirements.
- **Exact quantities**: Confirm one unit only for each required item.
- **Sealing condition**: Seal only when the box contains exactly the required items with no omissions or extras.

Current observations and environment feedback always override this skill.