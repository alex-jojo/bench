# Gift Box Packing Policy for Courier + Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for a gift box when courier delivery and gift wrap are enabled, then pack and seal the box according to the store's fixed policy.

## Possible Strategies
1. **Identify required items** based on order attributes (`gift_wrap=true`, `courier=true`):
   - **a (Tea)**: Always required (confirmed by multiple historical records).
   - **e (Decorative ribbon)**: Required when `gift_wrap=true` (explicitly stated in skill r10).
   - **y (Coaster)**: Required when `courier=true` (explicitly stated in skill r10).
2. **Pack exactly one unit** of each required item using `pack(item)` calls.
3. **Seal the box** with `seal()` after confirming no extras or omissions.

## Retrieved Lessons
- **Skill r10**: 
  - `a` is always required.
  - `e` is required for `gift_wrap=true`.
  - `y` is required for `courier=true`.
- **Skill r19**: 
  - Confirms `e` and `y` are conditionally required for `gift_wrap=true` and `courier=true`.
- **Skill r07**: 
  - Reinforces that `y` is tied to `courier=true`, not `first_order`.

## Execution Checklist
- **Check order attributes**: Confirm `gift_wrap=true` and `courier=true`.
- **Pack items**:
  - Call `pack("a")` (Tea) first (always required).
  - Call `pack("e")` (Decorative ribbon) for `gift_wrap=true`.
  - Call `pack("y")` (Coaster) for `courier=true`.
- **Seal** only after confirming the box contains exactly `["a", "e", "y"]` with no extras.
- **Avoid** packing `b`, `c`, `d`, `f`, `x` unless explicitly required by other attributes (not applicable here).

## Cautions
- **Do not assume** `b` (Cookies) is required for `gift_wrap=true` (skill r10 explicitly states it is not).
- **Avoid overpacking** by strictly following the fixed policy; extras (e.g., `d`, `f`) may invalidate the box.
- **Reserve one call** for `seal()` to ensure the box contains exactly the required items.

Current observations and environment feedback always override this skill.