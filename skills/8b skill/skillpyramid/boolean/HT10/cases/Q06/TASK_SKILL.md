# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a-f in sequence and applying the first true condition's rule. If all conditions are false, use the default option.

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f.
2. Apply the first true condition's hotel selection rule.
3. If all conditions are false, use the default selection logic.

## Retrieved Lessons
- **Condition b (train arrival)**: When the lead guest arrives via train (high-speed or conventional), select **Yunbo Hotel** as the default.
- **Condition f (multiple travelers)**: At least two people on the trip, but this does not override condition b.
- **Arrival time (d)**: Arrival at 20:40 is before 22:00, so d is false.
- **First visit (e)**: Lead guest has visited before, so e is false.
- **Meeting time (a)**: Meeting at 14:00 is after 09:00, so a is false.
- **Trip duration (c)**: Only one night, so c is false.

## Execution Checklist
1. **Check condition a**: Meeting at 14:00 is after 09:00 → **false**.
2. **Check condition b**: Lead guest arrives via high-speed train → **true**. Apply rule for train arrival.
3. **Select hotel**: Since condition b is true and evaluated first, select **Yunbo Hotel**.
4. **Verify other conditions**: Conditions c, d, e, f are false or irrelevant, so no overrides apply.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Ensure correct interpretation of arrival times and intercity transport types.
- Condition b takes precedence over other conditions when evaluated first.

Current observations and environment feedback always override this skill.