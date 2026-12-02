# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions in order of priority: condition `a` (meeting before 09:00), condition `b` (train arrival), and condition `c` (three-night stay). If all conditions are false, use the default option.

## Possible Strategies
1. **Check condition `a`**: The first meeting is at 08:30, which is strictly before 09:00. This makes condition `a` true.
2. **Apply condition-a priority rules**: When `a` is true, prioritize hotels using the order: Yunbo Hotel (highest priority) > Qinglan Hotel > Songting Hotel. Hechuan Hotel is excluded.
3. **Verify other conditions**: Since `a` is true, conditions `b` (train arrival) and `c` (three-night stay) are not evaluated.

## Retrieved Lessons
- **Condition-a-priority-rules**: When `a` is true, Yunbo Hotel is the highest priority, followed by Qinglan Hotel, and Songting Hotel. Hechuan Hotel is excluded.
- **Condition-a-hotel-selector**: Confirms the exclusion of Hechuan Hotel and the priority order when `a` is true.
- **HT-ht10-h20**: Highlights that train arrival (b = true) would select Songting Hotel, but this is overridden by condition `a`.

## Execution Checklist
1. **Confirm meeting time**: Verify the first meeting starts at 08:30 (strictly before 09:00), making condition `a` true.
2. **Apply priority rules**: Use the condition-a priority rules to select Yunbo Hotel as the highest priority option.
3. **Exclude conflicting conditions**: Since `a` is true, conditions `b` and `c` are not evaluated.

## Cautions
- **Condition order**: Always evaluate conditions in the order `a` → `b` → `c`. Condition `a` takes precedence even if other conditions (like `b`) are true.
- **Single-night stay**: The stay is for one night, so condition `c` (three consecutive nights) is false and does not apply.
- **Exclusion of Hechuan Hotel**: Ensure Hechuan Hotel is excluded when condition `a` is true.

Current observations and environment feedback always override this skill.