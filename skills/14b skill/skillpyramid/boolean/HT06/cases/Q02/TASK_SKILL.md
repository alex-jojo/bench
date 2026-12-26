# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip metadata against ordered conditions (a-f) to determine the correct hotel selection according to company policy.

## Possible Strategies
1. Parse trip metadata for relevant facts (arrival time, meeting schedule, travel mode, stay duration, etc.)
2. Evaluate conditions in strict priority order (a → b → c → d → e → f)
3. Map the first true condition to its corresponding hotel option
4. Apply default hotel selection if no conditions are met

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Conditions must be evaluated in strict order (a-f). Each condition must be explicitly defined as true/false based on trip metadata. The default hotel applies only when all conditions are false.
- **HT-ht06-h08**: When a is true (meeting starts before 09:00), Songting Hotel was incorrectly selected. This suggests a may not map to Songting Hotel.
- **HT-ht06-h16**: When a is true, Qinglan Hotel was incorrectly selected, implying a does not map to Qinglan.
- **HT-ht06-h02**: When a, b, and c are true, Qinglan Hotel is selected.
- **HT-ht06-h03**: When a and e are true, Songting Hotel is selected.
- **HT-ht06-h06**: When a, b, c are false, but d, e, f are true, the default hotel is applied (not Yunbo Hotel).

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the morning after check-in date.
   - In this case: Meeting starts at 09:30 → **a is false**
2. **Check Condition b**: Final intercity leg is a train (not bus/flight/car).
   - In this case: Flight + taxi → **b is false**
3. **Check Condition c**: Booking covers at least 3 consecutive nights.
   - In this case: 3 consecutive nights → **c is true**
4. **If c is true**, select the hotel mapped to condition c (Qinglan Hotel based on HT-ht06-h02).
5. **If no conditions are true**, apply the default hotel selection.

## Cautions
- Conditions must be evaluated in the exact specified order (a → b → c → d → e → f).
- Default hotel selection should only be used when all conditions are false.
- Arrival time comparisons must be in local destination time.
- Mappings between conditions and hotels are inferred from examples and may require further validation.

Current observations and environment feedback always override this skill.