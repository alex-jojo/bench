# Gift Box Packing by Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack items based on order attributes for a birthday and first_order profile using reusable conditional rules.

## Possible Strategies
1. **Identify required items** based on birthday and first_order attributes
2. **Pack one unit** of each required item using pack() tool
3. **Verify** box contains exactly required items before sealing

## Retrieved Lessons
- **Birthday cards (c)** are required when `birthday == true` (from multi-select-gb11-r04)
- **Tea (a) and Cookies (b)** are required when `first_order == true` (from multi-select-gb11-r04)
- **Tasting sample (d)** is required when `gift_wrap == false` (from multi-select-gb11-r04)
- **Avoid** adding items not explicitly required by profile (from multi-select-gb11-r12)

## Execution Checklist
- Confirm `birthday == true` and `first_order == true` in order attributes
- Pack exactly one unit of:
  - `a` (Tea) for first_order
  - `b` (Cookies) for first_order
  - `c` (Birthday card) for birthday
  - `d` (Tasting sample) for gift_wrap == false
- Verify box contains only these items before sealing
- Reserve one call to seal the box

## Cautions
- Do not include `e` (Decorative ribbon) when `gift_wrap == false`
- Avoid adding items like `f`, `x`, or `y` not explicitly required by profile
- Ensure no extra units of required items are packed
- Verify all required items are included before sealing

Current observations and environment feedback always override this skill.