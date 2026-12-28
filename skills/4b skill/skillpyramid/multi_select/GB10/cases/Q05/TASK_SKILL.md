# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, gift_wrap, member) and seal the box when complete.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes to determine inclusion.
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb10-r03**: If `gift_wrap` and `birthday` are true, pack `a`, `b`, `c`, and `f`.
- **multi-select-gb10-r18**: For `birthday: true`, `gift_wrap: true`, and `member: true`, pack `b`, `d`, `e`, `f`, and `x`.
- **multi-select-gb10-r05**: If `birthday` and `member` are true, pack `a`, `b`, and `d`.

## Execution Checklist
1. **Check attributes**: 
   - `birthday` is true → pack `c`.
   - `gift_wrap` is true → pack `e`, `f`.
   - `member` is true → pack `x`.
   - `first_order` is false → do not pack `b` or `d`.
2. **Pack required items**: `b`, `c`, `e`, `f`, `x`.
3. **Seal** the box after confirming it contains exactly one unit of each required item.

## Cautions
- Do not assume items are required based on attribute names; verify via policy rules.
- If `first_order` is false, `b` and `d` are not required.
- Ensure no extra items are packed; only required items are included.
- Current observations and environment feedback always override this skill.