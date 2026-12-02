# Hotel Selection with Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the first true condition from the prioritized evaluation sequence (a → b → c → d → e → f). If no conditions are met, select the default hotel.

## Possible Strategies
1. **Check Condition a**: If the first meeting starts strictly before 09:00 on the day after check-in (e.g., 08:59), prioritize this condition.
2. **Check Condition b**: If the lead guest arrives via train (conventional or high-speed), prioritize this condition.
3. **Check Condition c**: If the booking covers at least three consecutive nights, prioritize this condition.
4. **Default**: If all conditions are false, select the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **Train Arrival (Condition b)**: When the lead guest arrives by train, **Hechuan Hotel** is selected (from `train-arrival-hotel-selection`, `ht-ht11-h06`).
- **Meeting Time (Condition a)**: If the first meeting is before 09:00, delegate to condition-evaluation-logic (from `hotel-selection-for-condition-a`).
- **Three-Night Stay (Condition c)**: If the booking includes three consecutive nights, **Hechuan Hotel** is selected (from `ht-ht11-h10`, `ht11-h01-hechuan-hotel`).

## Execution Checklist
1. **Verify Condition a**: Confirm the first meeting starts strictly before 09:00 (e.g., 08:59).  
   - If true: Use the hotel mapped to condition a (unknown from context; default to condition-evaluation-logic).
2. **Verify Condition b**: Confirm the lead guest arrives via train (conventional passenger train).  
   - If true: Select **Hechuan Hotel** (from `train-arrival-hotel-selection`, `ht-ht11-h06`).
3. **Verify Condition c**: Confirm the booking covers at least three consecutive nights.  
   - If true: Select **Hechuan Hotel** (from `ht-ht11-h10`, `ht11-h01-hechuan-hotel`).
4. **Default**: If all conditions are false, select **Qinglan Hotel**.

## Cautions
- **Condition Priority**: Conditions are evaluated in strict order (a > b > c > d > e > f). Ensure no higher-priority condition is overlooked.
- **Ambiguity in Condition a**: If condition a is true but no hotel is explicitly mapped, rely on condition-evaluation-logic (default to Hechuan if train arrival is also true).
- **Train Arrival Conflicts**: If both condition a and b are true, condition a takes precedence, but the hotel selection for a is unclear. Prioritize train arrival (b) if condition a’s mapping is ambiguous.

Current observations and environment feedback always override this skill.