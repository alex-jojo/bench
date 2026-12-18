# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions (a, b, c, d, e, f) and priority rules, ensuring compliance with the specified evaluation order and overrides.

## Possible Strategies
1. Evaluate conditions in order: **a (early meeting)** → **b (intercity transport type)** → **c (three consecutive nights)**.
2. Use the first true condition's mapping. If all are false, apply default logic.
3. Apply overrides for **d (arrival time ≥ 22:00)** and **e (first visit)** when applicable.
4. Exclude specific hotels based on observed patterns (e.g., avoid Hechuan Hotel for condition a with coach arrival).

## Retrieved Lessons
- **Condition a (early meeting)**: If true and **b (train arrival)** is false, select **Hechuan Hotel**.
- **Condition c (three consecutive nights)**: Select **Qinglan Hotel** only if it is the first true condition.
- **Condition d (arrival ≥ 22:00)**: Exclude **Hechuan Hotel** when true, but this does not apply here (arrival is 21:59).
- **Condition e (first visit)**: Validates the lead guest's first visit, but does not directly influence hotel selection unless combined with other conditions.

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:59 (strictly before 09:00) → **True**.
2. **Check condition b**: Arrival by intercity coach → **False** (train is required for b = true).
3. **Check condition c**: 3 consecutive nights → **True**, but a is already true and takes priority.
4. **Check condition d**: Arrival at 21:59 (before 22:00) → **False**.
5. **Check condition e**: First visit → **True** (but no override applies here).
6. **Check condition f**: 2 travelers → **True**, but not directly relevant to hotel selection.
7. **Apply priority rules**: Condition a is the first true condition. Since b is false, select **Hechuan Hotel** as the default for condition a.
8. **Exclude overrides**: No applicable overrides (d is false, and b is false).

## Cautions
- Ensure condition evaluation order (a → b → c) is strictly followed.
- Avoid selecting **Qinglan Hotel** when condition a is true (as per HT-ht10-h16).
- Double-check arrival time (21:59) to confirm d = false.
- Do not apply overrides for d or e unless explicitly required by the conditions.

Current observations and environment feedback always override this skill.