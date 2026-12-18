# Hotel Selection via Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), and c (consecutive nights) in that priority. 
2. **Condition Mapping**: Use historical feedback to eliminate incorrect hotels for specific conditions. For example:
   - **Condition a (true)**: Rule out Songting Hotel (HT-ht04-h17) and consider Hechuan Hotel (HT-ht04-h07) as a potential match.
   - **Condition e (true)**: If a is false, rule out Yunbo Hotel (HT-ht04-h10).
3. **Default Handling**: If all primary conditions (a, b, c) are false, use the default based on untested factors (d, e, f).

## Retrieved Lessons
- **HT-ht04-h17**: When condition a is true (meeting before 09:00), Songting Hotel is incorrect.
- **HT-ht04-h07**: When condition a is true (meeting before 09:00), Hechuan Hotel was correct in a similar scenario.
- **HT-ht04-h10**: When condition e is true (first visit) and condition a is false, Yunbo Hotel is invalid.
- **condition-evaluation-hotel-selection**: Conditions must be evaluated in the fixed order (a, b, c), with the first true condition overriding subsequent ones.

## Execution Checklist
1. **Check Condition a**: Verify if the meeting starts strictly before 09:00 (e.g., 08:30). 
   - **True**: Rule out Songting Hotel. Consider Hechuan Hotel as a candidate.
   - **False**: Proceed to check condition b.
2. **Check Condition b**: Confirm if the lead guest's intercity leg is a train (e.g., high-speed train).
   - **True**: If a is already true, condition b is secondary. If a is false, prioritize b.
3. **Check Condition c**: Ensure the booking covers at least three consecutive nights.
   - **True**: Select the hotel associated with this condition.
   - **False**: Proceed to evaluate remaining conditions (d, e, f) if all a, b, c are false.
4. **Default Handling**: If all a, b, c are false, evaluate d (arrival time), e (first visit), and f (group size) to determine the default.

## Cautions
- **Condition Priority**: Conditions must be evaluated in the fixed order (a, b, c). Incorrect feedback may require re-evaluating earlier conditions.
- **Ambiguity in Mapping**: The exact mapping of conditions to hotels is not standardized. Historical feedback (e.g., HT-ht04-h07) provides guidance but may not cover all scenarios.
- **Dynamic Feedback**: Current observations and environment feedback always override this skill. Re-evaluate conditions if new data is available.

Current observations and environment feedback always override this skill.