# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions, prioritizing the first true condition among a, b, c, and using the default if all are false.

## Possible Strategies
1. **Check Condition a**: If the first meeting is strictly before 09:00 on the day after check-in, apply priority rules (Yunbo > Qinglan > Songting) and exclude Hechuan Hotel.
2. **Check Condition b**: If the lead guest arrives by train (high-speed or conventional), select Yunbo Hotel based on priority rules.
3. **Check Condition c**: If the booking covers at least three consecutive nights, apply specific rules for extended stays.
4. **Default**: If none of the above conditions apply, select the default hotel.

## Retrieved Lessons
- **Condition b (Train Arrival)**: When the lead guest arrives by train (high-speed or conventional), select **Yunbo Hotel** as it aligns with the priority rules for train arrivals.
- **Priority Rules**: When condition a is false but condition b is true, **Yunbo Hotel** is selected due to its higher priority in train-related scenarios.
- **Exclusion of Hechuan Hotel**: Hechuan Hotel is excluded when condition a is true or when other priority rules apply, but it is not excluded in this scenario since condition a is false.

## Execution Checklist
1. **Verify Arrival Method**: Confirm the lead guest's intercity leg is a high-speed train (condition b = true).
2. **Check Meeting Time**: Confirm the first meeting is at 14:00 (condition a = false).
3. **Check Booking Duration**: Confirm the trip covers one night (condition c = false).
4. **Apply Priority Rules**: Since condition b is true and evaluated first, select **Yunbo Hotel** based on the priority rules for train arrivals.
5. **Ensure No Conflicts**: Validate that no other conditions (d, e, f) override the selection, but in this case, they do not apply.

## Cautions
- **Condition Evaluation Order**: Ensure conditions are evaluated in the order a → b → c. Do not skip or reorder conditions.
- **Priority Rules**: Use the correct priority order (Yunbo > Qinglan > Songting) when applicable, but exclude Hechuan Hotel only when condition a is true.
- **Default Rule**: Only use the default if all conditions (a, b, c) are false, which is not the case here.

Current observations and environment feedback always override this skill.