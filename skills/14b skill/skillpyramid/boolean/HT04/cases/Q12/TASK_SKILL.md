# Hotel Selection Based on Ordered Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel by evaluating three ordered conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply a default selection.

## Possible Strategies
1. Parse trip facts (arrival time, meeting time, travel method, visit status, stay duration, group size)
2. Evaluate conditions in order using task-defined logic
3. Map first true condition to corresponding hotel option

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Ordered conditional evaluation pattern
- **HT-ht04-abstract**: General hotel selection framework
- **HT-ht04-h03**: Arrival time and first visit handling
- **HT-ht04-h05**: Meeting time and train arrival correlations
- **HT-ht04-h09**: First visit and train arrival patterns
- **HT-ht04-h12**: Default selection logic when conditions fail

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in
   - In this case, the meeting starts at 08:30 (true)
2. **If a is true**, select the hotel mapped to this condition
   - Based on HT-ht04-h05, when a is true, the hotel might be Qinglan Hotel
3. **If a is false**, evaluate condition b: Final intercity leg is a train (true)
   - However, since a is true, b is not evaluated
4. **If b is true**, select the hotel mapped to this condition
   - Not applicable here due to condition a being true
5. **If b is false**, evaluate condition c: Booking covers at least three consecutive nights (false)
   - Not applicable here
6. **If all conditions are false**, apply the default hotel selection
   - Not applicable here

## Cautions
- Ensure condition evaluation order is strictly followed (a → b → c)
- Verify arrival time interpretation (22:00 cutoff)
- Confirm train travel status affects condition b
- Validate three-night stay requirement for condition c
- Default hotel selection logic remains ambiguous without explicit mappings

Current observations and environment feedback always override this skill.