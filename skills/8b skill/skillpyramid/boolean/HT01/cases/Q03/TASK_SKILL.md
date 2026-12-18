# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on trip conditions and company policy using a prioritized evaluation of conditions a (early meeting), b (train arrival), c (three-night stay), and a default option.

## Possible Strategies
1. **Check condition a**: If the first meeting is before 09:00, select Qinglan Hotel.
2. **Check condition b**: If a is false but the lead guest arrived via train, select Yunbo Hotel.
3. **Check condition c**: If b is false but the stay includes three consecutive nights, select Hechuan Hotel.
4. **Default**: If all conditions fail, select Qinglan Hotel.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Confirmed by H05 and H10, maps to Qinglan Hotel.
- **Condition b (train arrival)**: Confirmed by H03 and H16, maps to Yunbo Hotel.
- **Condition c (three consecutive nights)**: Confirmed by H15 and H20, maps to Hechuan Hotel.
- **Default**: Confirmed by H12 and H14, defaults to Qinglan Hotel.

## Execution Checklist
- **Verify condition a**: The first meeting starts at 08:30 (before 09:00) → **True**. Select **Qinglan Hotel**.
- **Check condition b**: Arrival via high-speed train → **True**, but condition a already triggers.
- **Check condition c**: 3-night stay → **True**, but condition a takes priority.
- **Default**: Not needed since condition a is true.

## Cautions
- Conditions must be evaluated in strict order: **a → b → c → default**.
- Ensure accurate time and travel method data for condition validation.
- The default selection is **Qinglan Hotel** only if all conditions fail.

Current observations and environment feedback always override this skill.