# Gift Box Policy Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items based on `member` and `gift_wrap` attributes, ensuring exactly one unit of each required item is included and no extraneous items are added.

## Possible Strategies
1. Identify items required by `member` and `gift_wrap` attributes
2. Pack one unit of each required item
3. Seal the box when all required items are packed

## Retrieved Lessons
- **multi-select-gb12-r08**: Item `b` (Cookies) is packed when `member` is true
- **multi-select-gb12-r03**: Birthday card inclusion logic (not applicable here)
- **multi-select-gb12-r07**: Gift wrap and member status correlation (indirectly supports item selection)

## Execution Checklist
1. Confirm `member` is true: Pack one unit of **b (Cookies)**
2. Confirm `gift_wrap` is true: Pack one unit of **e (Decorative ribbon)**
3. Verify no other items are required based on current attributes
4. Use `pack(item)` for each required item
5. Call `seal()` when exactly one unit of each required item is in the box and no others

## Cautions
- Do not assume items are required without explicit attribute correlation
- Verify no duplicate items are packed
- Ensure seal is called only after all required items are packed

Current observations and environment feedback always override this skill.