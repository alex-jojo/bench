# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel (Songting, Yunbo, Hechuan, or Qinglan) based on a hierarchical evaluation of conditions derived from the trip itinerary.

## Possible Strategies
Evaluate conditions in a strict hierarchical order, applying the first true condition to determine the hotel selection. If no conditions are met, use the default (Songting Hotel).

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation**: Conditions must be evaluated in a strict order (a > b > c > d > e > f), with specific mappings to hotels.
- **HT-ht05-h18**: When a (early meeting) and e (first visit) are true, Yunbo Hotel is selected.
- **HT-ht05-h07**: When e (first visit) and d (late arrival) are true, Hechuan Hotel is selected.
- **HT-ht05-h20**: If conditions a, c, and d are true, Qinglan Hotel may be selected, but this depends on the condition hierarchy.

## Execution Checklist
1. **Parse trip details**: Identify which of the six facts (a-f) apply to the itinerary.
   - a: Meeting starts before 09:00 on the day after check-in.
   - b: Final intercity leg is a train.
   - c: Stay is at least 3 consecutive nights.
   - d: Arrival at or after 22:00 on check-in date.
   - e: Lead guest's first visit to the city.
   - f: At least two travelers.

2. **Map facts to conditions**: Combine facts into three ordered conditions, ensuring each of the six facts is used exactly once. Example mappings:
   - Condition 1: a AND e (early meeting and first visit)
   - Condition 2: b AND c (train arrival and 3+ nights)
   - Condition 3: d OR f (late arrival or multiple travelers)

3. **Evaluate conditions in order**:
   - If Condition 1 (a AND e) is true, select **Yunbo Hotel**.
   - If Condition 2 (b AND c) is true, select **Hechuan Hotel**.
   - If Condition 3 (d OR f) is true, select **Qinglan Hotel**.
   - If none are true, select the **default (Songting Hotel)**.

4. **Verify against the trip details**:
   - a is true (meeting at 08:30).
   - e is true (first visit).
   - b is true (high-speed train).
   - c is true (3 nights).
   - d is false (arrival at 19:30).
   - f is true (2 travelers).

5. **Apply the first true condition**:
   - Condition 1 (a AND e) is true, so **Yunbo Hotel** is selected.

## Cautions
- The exact grouping of facts into conditions may vary per instance, requiring careful mapping.
- Ensure the condition hierarchy aligns with the task's ordered evaluation (a > b > c > d > e > f).
- The default (Songting Hotel) is only used if all conditions are false.
- Conflicts between conditions (e.g., multiple true conditions) must be resolved by strict hierarchical evaluation.

Current observations and environment feedback always override this skill.