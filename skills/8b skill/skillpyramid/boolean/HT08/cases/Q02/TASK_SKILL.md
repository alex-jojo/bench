# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a (early morning meeting), b (train arrival), and c (three-night stay) in order. If all are false, use the default option.

## Possible Strategies
1. **Check Condition a**: Determine if the first meeting is strictly before 09:00 on the day after check-in.
2. **Check Condition b**: Verify if the lead guest's final intercity leg is a train (true) or other transport (false).
3. **Check Condition c**: Confirm if the booking covers at least three consecutive nights.
4. **Default**: If all conditions are false, use the default hotel based on other factors.

## Retrieved Lessons
- **Condition a (early meeting)**: Select **Songting Hotel** when true (e.g., meeting at 08:45).
- **Condition b (train arrival)**: Select **Qinglan Hotel** when true.
- **Condition c (three-night stay)**: Select **Hechuan Hotel** when true.
- **First-time visitor (e = true)**: Overrides condition-based selection if explicitly stated in the trip details.

## Execution Checklist
1. **Verify Meeting Time**: Confirm the first meeting is at 08:45 (before 09:00) → **Condition a is true**.
2. **Check Intercity Transport**: The lead guest arrived by flight → **Condition b is false**.
3. **Confirm Stay Duration**: 4 consecutive nights → **Condition c is true**.
4. **Evaluate Conditions in Order**: Since **Condition a is true**, prioritize it over other conditions.
5. **Check for Overrides**: The lead guest is visiting for the first time (e = true), but this is not part of the primary conditions (a, b, c). Use it only if all primary conditions are false.

## Cautions
- **Condition a takes precedence** even if other conditions (like c) are also true.
- **Flight arrivals (b = false)** require default handling if all primary conditions are false.
- **First-time visitor (e = true)** is not part of the primary conditions but may influence the default selection if needed.

Current observations and environment feedback always override this skill.