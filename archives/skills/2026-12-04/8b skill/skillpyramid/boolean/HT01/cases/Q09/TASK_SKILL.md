# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in priority order (a > b > c). If all conditions are false, apply the default policy.

## Possible Strategies
1. Check if the first meeting starts before 09:00 (condition a)
2. Verify if the lead guest arrives by train (condition b)
3. Confirm if the booking covers three consecutive nights (condition c)
4. If all conditions are false, use the default hotel selection

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: When true, Songting Hotel is selected (HT-ht01-h10). This is confirmed by feedback ruling out Yunbo Hotel for condition a.
- **Condition b (train arrival)**: When true, Qinglan Hotel is selected (hotel-selection-train-arrival). This applies if no higher-priority condition (a) is met.
- **Condition c (three consecutive nights)**: Not applicable here (only 2 nights).
- **Default policy**: Applies only if all conditions (a, b, c) are false. Not needed in this case.

## Execution Checklist
1. **Check condition a**: The first meeting starts at 08:20 (before 09:00) → **Condition a is true**.
2. **Evaluate priority**: Since condition a is true, it overrides conditions b and c.
3. **Select hotel**: Based on condition a, choose **Songting Hotel** (confirmed by HT-ht01-h10).

## Cautions
- **Condition priority**: Always evaluate a > b > c. Even if condition b (train arrival) is true, condition a takes precedence.
- **Stay duration**: The 2-night stay (not 3 consecutive nights) makes condition c false.
- **Arrival time**: While arrival at 23:10 satisfies condition d (after 22:00), condition d is not part of the primary evaluation (only a, b, c are prioritized).
- **First visit status**: The lead guest has visited before (condition e is false), but this does not affect the primary conditions.

Current observations and environment feedback always override this skill.