# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy conditions and trip details, prioritizing conditions in the specified order.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. In this case, the meeting starts at 08:30, satisfying condition a.
2. **Condition a Priority**: If condition a is true, it overrides other conditions (b, c, d, e, f). According to HT-ht03-h09, condition a maps to **Songting Hotel**.
3. **Train Arrival (Condition b)**: The lead guest arrives via high-speed train, making condition b true. However, condition a takes precedence, so train arrival logic (e.g., Yunbo Hotel) is not applied.
4. **Three-Night Stay (Condition c)**: The stay is for 3 consecutive nights, but condition a is already true, so this is not evaluated further.
5. **Default Option**: If all conditions are false, the default is **Songting Hotel** (per HT-ht03-h15 feedback).

## Retrieved Lessons
- **HT-ht03-h09**: When condition a (meeting at 08:30) is true, the correct hotel is **Songting Hotel**.
- **HT-ht03-h15**: Condition a rules out **Yunbo Hotel** when true.
- **train-arrival-hotel-selector**: Train arrival (condition b) typically maps to **Yunbo Hotel**, but condition a overrides this priority.

## Execution Checklist
- **Check Condition a**: Confirm the meeting starts before 09:00 (08:30 satisfies this).
- **Prioritize Condition a**: Since a is true, skip evaluating other conditions.
- **Select Hotel**: Based on condition a, choose **Songting Hotel**.
- **Validate Feedback**: Ensure no conflicting feedback (e.g., HT-ht03-h07's Qinglan Hotel) overrides this conclusion.

## Cautions
- **Condition Conflicts**: If multiple conditions (e.g., a and b) are true, prioritize condition a.
- **Feedback Limitations**: Incorrect feedback only eliminates the submitted label; the correct label remains unknown.
- **Default Rule**: Use **Songting Hotel** as a fallback if all conditions are false.

Current observations and environment feedback always override this skill.