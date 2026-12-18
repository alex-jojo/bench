# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on condition evaluation for business trips with specific arrival and meeting details.

## Possible Strategies
1. Evaluate condition **a** (meeting starts strictly before 09:00 on the day after check-in). If true, select the hotel associated with **a**.
2. If **a** is false, evaluate condition **b** (train arrival). If true, select the hotel associated with **b**.
3. If **b** is false, evaluate condition **c** (three consecutive nights). If true, select the hotel associated with **c**.
4. If all three conditions are false, use the default hotel selection based on arrival time (d) and first visit (e).

## Retrieved Lessons
- When the lead guest's intercity leg is a train (condition `b = true`), the required hotel is **Qinglan Hotel** (HT-ht06-h10, HT-ht06-h15).
- Condition **a** (meeting before 09:00) excludes "Songting Hotel" (HT-ht06-h12, HT-ht06-h01).
- Condition **d** (arrival after 22:00) may influence selection if conditions a, b, and c are false (HT-ht06-h06).

## Execution Checklist
- **Check meeting time**: The first meeting starts at 09:10, so **a = false**.
- **Verify intercity transport**: The lead guest arrives by train, so **b = true**.
- **Confirm stay duration**: The trip spans 5 nights, so **c = true** (but **b** takes precedence).
- **Apply condition priority**: Since **b = true**, select **Qinglan Hotel** without evaluating **c**.
- **Validate arrival time**: Arrival at 23:10 satisfies **d = true**, but **b** already determines the selection.

## Cautions
- Prioritize **b** (train arrival) as the primary condition for selecting Qinglan Hotel.
- Avoid "Songting Hotel" when **a** is true.
- Ensure accurate identification of intercity transport type (train vs. flight).
- The default option (for **d = true**) remains ambiguous without explicit mapping rules.

Current observations and environment feedback always override this skill.