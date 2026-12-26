# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (meeting before 09:00), b (train arrival), and c (3-night stay) in order of priority. If none are met, use the default option.

## Possible Strategies
1. **Check Condition a**: If the first meeting is before 09:00 (e.g., 08:30), select **Hechuan Hotel** (from HT-ht01-h04).
2. **Check Condition b**: If the lead guest arrives via train (e.g., high-speed train), select **Qinglan Hotel** (from hotel-selection-train-arrival).
3. **Check Condition c**: If the stay includes 3 consecutive nights, evaluate lower-priority conditions first.
4. **Default**: If all conditions fail, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Selects **Hechuan Hotel** (HT-ht01-h04).
- **Condition b (train arrival)**: Selects **Qinglan Hotel** (hotel-selection-train-arrival).
- **Condition c (3-night stay)**: Evaluated only if a and b are false (HT-ht01-h11).
- **Priority Order**: Conditions are evaluated as a → b → c (HT-ht01-h07).

## Execution Checklist
- **Check if meeting starts before 09:00**: The first meeting is at 08:30 → **Condition a is true**.
- **Select Hechuan Hotel** for condition a (highest priority).
- **Verify no higher-priority conditions apply**: Condition a is true, so no need to check b or c.
- **Ensure group size and visit status are accounted for**: Two travelers (f = true), first visit (e = true) — these do not override condition a.

## Cautions
- **Condition a overrides b**: Even if both a and b are true, a takes precedence.
- **Default hotel is Qinglan Hotel** only if all conditions (a, b, c) are false.
- **Train arrival (b)** is true but secondary to condition a in this case.

Current observations and environment feedback always override this skill.