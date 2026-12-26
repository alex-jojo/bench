# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined conditions (a, c, d, e, b, f) in a fixed priority order to determine the appropriate contract hotel, with fallback to a default option if no conditions are met.

## Possible Strategies
Evaluate conditions in the order: a > c > d > e > b > f. Use the first true condition to select the hotel. If no conditions are met, apply the default hotel selection rule.

## Retrieved Lessons
- **hotel-selection-condition-evaluator**: Provides the hierarchical framework for condition evaluation.
- **hotel-selection-condition-framework**: Defines the ordered priority for condition evaluation.
- **HT-ht05-h12**: Contains provisional logic for mapping conditions to hotels, including the use of default hotel (Yunbo Hotel) when conditions are not met.

## Execution Checklist
1. **Parse Trip Details**: Identify the six facts (a-f) from the trip itinerary.
   - a: Meeting starts strictly before 09:00 on the morning after check-in. (False in this case)
   - c: Booking covers at least three consecutive nights. (True)
   - d: Arrival at or after 22:00 on the check-in date. (True)
   - e: Lead guest's first visit to the destination. (True)
   - b: Final intercity leg is a train. (True)
   - f: At least two people on the trip. (True)

2. **Construct Conditions**: Use the six facts to form three conditions, each using two facts, ensuring each fact is used exactly once across the three conditions. For example:
   - Condition 1: a (False)
   - Condition 2: c AND d (True)
   - Condition 3: e AND f (True)

3. **Evaluate Conditions**: Check conditions in order (a > c > d > e > b > f). The first true condition determines the hotel selection.
   - Condition 2 (c AND d) is true, so the hotel mapped to this condition is selected.

4. **Map to Hotel**: Based on the retrieved skills, if condition 2 (c AND d) is true, the hotel is likely **Hechuan Hotel** (as seen in HT-ht05-h08 where similar conditions map to Hechuan).

5. **Default Fallback**: If all conditions are false, select **Yunbo Hotel** as the default.

## Cautions
- Requires precise mapping of conditions to hotel options not explicitly provided in the task context.
- Must ensure each of the six facts is used exactly once across the three conditions.
- The correct hotel mapping depends on instance-specific rules not fully detailed in the task description.

Current observations and environment feedback always override this skill.