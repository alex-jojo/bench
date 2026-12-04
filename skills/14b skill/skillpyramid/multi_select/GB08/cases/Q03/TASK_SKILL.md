# Gift Box Packing for Profile-04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift boxes based on customer attributes (birthday, first_order, member)

## Possible Strategies
Evaluate shelf items against customer attributes (birthday, first_order, member) to determine required inclusions based on store policy allowing up to two attribute dependencies per item

## Retrieved Lessons
- **multi-select-gb08-r07**: When `first_order` is true, items `a` (Tea) and `b` (Cookies) are required. Other items like `c` (Birthday card) are not required when `birthday` is false.
- **multi-select-gb08-r16**: When `birthday` is true, item `c` (Birthday card) is required. Failure to include it led to task failure in R16.
- **multi-select-gb08-r11**: Exact unit quantity enforcement for required items (one unit per required item).

## Execution Checklist
1. Check customer attributes: `birthday` = true, `first_order` = true, `member` = true.
2. Pack exactly one unit of `a` (Tea) and `b` (Cookies) because `first_order` is true.
3. Pack exactly one unit of `c` (Birthday card) because `birthday` is true.
4. Avoid packing any other items (`d`, `e`, `f`, `x`, `y`) as they are not required under the current attributes.
5. Seal the box only after confirming the presence of `a`, `b`, and `c` with no extras.

## Cautions
- Strictly follow policy limits (max 2 attributes per item).
- Avoid assuming item requirements not explicitly derivable from given attributes.
- Ensure sealing only occurs after complete packing with exactly one unit of each required item.

Current observations and environment feedback always override this skill.