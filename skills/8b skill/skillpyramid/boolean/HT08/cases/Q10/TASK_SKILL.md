# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's first visit status (e) and other trip conditions using a structured evaluation workflow.

## Possible Strategies
1. **Check for first visit (e = true)**: If the lead guest is visiting the city for the first time, select **Hechuan Hotel** directly.
2. **Evaluate conditions a → b → c**: If e is false, check if any of the three primary conditions (a, b, c) are true. 
   - **Condition a**: A meeting starts strictly before 09:00 on the day after check-in. 
   - **Condition b**: The lead guest arrives by train (final intercity leg is a train). 
   - **Condition c**: The booking covers at least three consecutive nights.
3. **Default fallback**: If all three conditions are false, use the default selection based on arrival time (d) and group size (f).

## Retrieved Lessons
- **HT-ht08-h17**: When e = true (first visit), override all other conditions and select **Hechuan Hotel**.
- **hotel-selection-a**: If condition a is true, select **Songting Hotel**.
- **HT-ht08-h01**: If condition b is true (train arrival), select **Qinglan Hotel**.
- **HT-ht08-h04**: Exclude **Songting Hotel** if condition a is true due to feedback.

## Execution Checklist
1. **Confirm first visit (e = true)**:
   - The lead guest is visiting the city for the first time. 
   - **Action**: Select **Hechuan Hotel** directly.
2. **Check conditions a, b, c**:
   - **Condition a**: Meeting at 14:00 (after 09:00) → **false**.
   - **Condition b**: Final intercity leg is a flight → **false**.
   - **Condition c**: Trip covers one night → **false**.
3. **Default fallback**:
   - All conditions a, b, c are false.
   - **Group size (f = true)**: 3 travelers.
   - **Arrival time (d = false)**: 20:40 is before 22:00.
   - **Action**: Use default selection. Since e = true, **Hechuan Hotel** is selected.

## Cautions
- **First visit (e = true)** always overrides other conditions.
- **Arrival time (d)** is critical for default fallback but not applicable here.
- **Group size (f)** confirms the trip has multiple travelers but does not directly affect hotel selection.
- **Feedback**: Ensure no hardcoded mappings remain; rely on condition evaluation.

Current observations and environment feedback always override this skill.