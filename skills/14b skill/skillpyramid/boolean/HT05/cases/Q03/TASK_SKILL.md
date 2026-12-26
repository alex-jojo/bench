# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel (Songting, Yunbo, Hechuan, or Qinglan) based on the company's travel policy, using a hierarchical evaluation of conditions (a > b > c > d > e > f) and mapping the first true condition to a specific hotel.

## Possible Strategies
Evaluate conditions in the order a > b > c > d > e > f. For each condition, determine if it is true based on the trip details. Select the first true condition and map it to the corresponding hotel. If no conditions are true, apply the default hotel (Songting Hotel).

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation**: Conditions must be evaluated strictly in the predefined order (a > b > c > d > e > f). Each condition-specific skill must be applied only when its corresponding condition is the first true condition in the hierarchy.
- **HT-ht05-h20**: When conditions a, c, d, and f are true but the correct hotel is Qinglan, the conditions evaluated must be false. This suggests that the conditions for this instance may involve negated logic or combinations not explicitly stated in the task definition.
- **HT-ht05-h18**: If a is true (meeting starts before 09:00) and e is true (first visit), the hotel is Yunbo. This provides a partial mapping for condition a, but the scenario here has e as false.

## Execution Checklist
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. In this case, the meeting starts at 08:59 (true).
2. **If a is true**: Map to the hotel associated with condition a. Based on HT-ht05-h18, if a is true and e is false, the hotel might be Yunbo.
3. **If a is false, evaluate condition b**: Check if the lead guest's final intercity leg is a train (true here, as arrival is by conventional passenger train).
4. **If b is true**: Map to the hotel associated with condition b. However, no explicit mapping for b is provided in the retrieved skills.
5. **If b is false, evaluate condition c**: Check if the booking covers at least three consecutive nights (true here).
6. **If c is true**: Map to the hotel associated with condition c. No explicit mapping for c is provided.
7. **If all conditions a, b, c are false**: Apply the default hotel (Songting Hotel).

## Cautions
- Conditions must be evaluated strictly in the predefined order (a > b > c > d > e > f). Skipping or reordering conditions may lead to incorrect hotel selection.
- The mapping between conditions and hotels is not explicitly defined in the task structure. The retrieved skills provide partial mappings (e.g., a → Yunbo if e is true), but these may not apply directly to all scenarios.
- The default hotel (Songting Hotel) should be used only when all conditions are false. In this scenario, since a is true, the default is not applicable.
- The correct hotel for condition a (meeting before 09:00) is not definitively stated in the retrieved skills. Additional examples or explicit mappings would improve accuracy.

Current observations and environment feedback always override this skill.