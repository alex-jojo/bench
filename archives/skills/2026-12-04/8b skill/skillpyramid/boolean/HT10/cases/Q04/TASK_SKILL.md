# Hotel Selection Policy Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a (early meeting), b (train arrival), and c (three-night stay) in order, using priority rules when applicable.

## Possible Strategies
1. **Check Condition `a`**: Determine if the meeting starts strictly before 09:00 on the day after check-in. If true, apply priority rules to select a hotel (excluding Hechuan Hotel).
2. **Evaluate Condition `b`**: If `a` is false, check if the lead guest arrived by train. If true, select Songting Hotel.
3. **Check Condition `c`**: If both `a` and `b` are false, confirm if the booking covers at least three consecutive nights. If true, select the hotel based on additional criteria.
4. **Default Rule**: If all conditions fail, use the default selection (Qinglan Hotel if no other conditions apply).

## Retrieved Lessons
- **Condition `a` Priority Rules**: When `a` is true (meeting before 09:00), prioritize Yunbo Hotel first, followed by Qinglan Hotel, and exclude Hechuan Hotel. 
- **Train Arrival Rule**: If the lead guest arrives by train (`b` is true), select Songting Hotel, but this is only evaluated if `a` is false.
- **First Visit Exclusion**: If the lead guest has visited before (`e` is true), Qinglan Hotel is selected when `f` (≥2 people) is also true, but this does not apply here.

## Execution Checklist
1. **Check Meeting Time**: Confirm the first meeting after check-in starts at 08:20 (before 09:00), making condition `a` **true**.
2. **Apply Priority Rules**: Since `a` is true, exclude Hechuan Hotel and prioritize Yunbo Hotel. However, if there is a conflict (e.g., other conditions overriding), follow the priority order: Yunbo > Qinglan > Songting.
3. **Verify Arrival Method**: The lead guest arrived by car, so condition `b` is **false**.
4. **Check Stay Duration**: The trip is for 2 nights, so condition `c` is **false**.
5. **Final Selection**: Based on condition `a` being true, apply the priority rules. If Yunbo Hotel is available, select it. If not, proceed to Qinglan Hotel.

## Cautions
- **Condition Conflicts**: If multiple conditions are true simultaneously (e.g., `a` and `b`), prioritize condition `a` as it is evaluated first.
- **Priority Rules**: Ensure the priority order (Yunbo > Qinglan > Songting) is strictly followed when `a` is true.
- **Exclusions**: Hechuan Hotel is explicitly excluded when `a` is true, but Yunbo Hotel remains the top priority unless otherwise specified.

Current observations and environment feedback always override this skill.