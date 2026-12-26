# Hotel Selection Based on Travel Policy Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel conditions, prioritizing the first true condition from a predefined set of criteria.

## Possible Strategies
Evaluate conditions a, b, c, d, e, f in order. If any condition is true, select the corresponding hotel. If none apply, use the default. Conditions prioritize arrival method (train), meeting time, and stay duration.

## Retrieved Lessons
- HT-ht12-h15: Select Songting Hotel when condition b (train arrival) is true.
- HT-ht12-h01: Select Songting Hotel when condition a (meeting before 09:00) is true.
- HT-ht12-h09: Select Hechuan Hotel when condition c (three-night stay) is true.

## Execution Checklist
1. Check if condition a (meeting starts before 09:00) is true. The meeting starts at 09:00, so condition a is false.
2. Check if condition b (train arrival) is true. The lead guest arrives by conventional passenger train, so condition b is true.
3. Since condition b is true, select Songting Hotel as per HT-ht12-h15.
4. Verify that conditions are evaluated in strict order and that train arrival (condition b) takes precedence over other conditions when applicable.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f).
- Prioritize train arrival (condition b) over meeting time (condition a) when both are true.
- Verify all facts are applied exactly once and that the default is used only when all conditions are false.
- Current observations and environment feedback always override this skill.