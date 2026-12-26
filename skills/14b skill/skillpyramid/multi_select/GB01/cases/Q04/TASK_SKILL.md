# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to conditional rules based on order attributes: `first_order`, `member`, and delegated conditional logic for `birthday`, `gift_wrap`, and `courier`.

## Possible Strategies
1. Use `conditional-item-inclusion` for items `c`, `e`, and `f` based on `birthday`, `gift_wrap`, and `courier` attributes.
2. Explicitly pack `a` (Tea) and `b` (Cookies) when `first_order` and `member` are both true.
3. Avoid packing unneeded items like `d`, `x`, or `y` unless explicitly required.

## Retrieved Lessons
- **conditional-item-inclusion**: Handles conditional inclusion of `c` (Birthday card), `e` (Decorative ribbon), and `f` (Extra cushioning pad) based on `birthday`, `gift_wrap`, and `courier` attributes.
- **multi-select-gb01-r12**: Requires `a` and `b` when `first_order` and `member` are true.
- **multi-select-gb01-r18**: Avoids adding `a`/`b` unless confirmed by examples, but this is overridden by explicit rules in r12 for this profile.

## Execution Checklist
1. Check if `first_order` and `member` are both true. If yes, pack `a` (Tea) and `b` (Cookies).
2. Use `conditional-item-inclusion` to evaluate `birthday`, `gift_wrap`, and `courier`:
   - If `birthday` is true, pack `c` (Birthday card).
   - If `gift_wrap` is true, pack `e` (Decorative ribbon).
   - If `courier` is true, pack `f` (Extra cushioning pad).
3. Ensure no extra copies of any items are added.
4. Seal the box only when all required items are present and no unneeded items are included.

## Cautions
- Do not assume item requirements based on names alone; verify against conditional rules.
- Ensure `a` and `b` are only packed when `first_order` and `member` are both true.
- Avoid including `d`, `x`, or `y` unless explicitly required by other rules.
- Do not override `conditional-item-inclusion` logic for `c`, `e`, and `f`.

Current observations and environment feedback always override this skill.