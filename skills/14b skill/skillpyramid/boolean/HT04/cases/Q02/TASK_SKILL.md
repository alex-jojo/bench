# Hotel Selection Based on Ordered Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel by evaluating three ordered conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply a default selection.

## Possible Strategies
Evaluate conditions in the order: a → b → c. Each condition uses specific facts from the trip details. The first true condition determines the hotel selection. If all are false, use the default.

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Provides the core logic for conditional evaluation. Conditions must be evaluated in strict sequence (a first, then b, then c).
- **HT-ht04-h05**: Demonstrates handling of arrival times and meeting schedules. When a is true (meeting starts before 09:00), the hotel might be Qinglan.
- **HT-ht04-h03**: Shows that combinations like (b AND c) can map to Songting Hotel.

## Execution Checklist
1. **Parse trip details**:
   - Check if the meeting starts strictly before 09:00 on the morning after check-in (a).
   - Determine if the final intercity leg is a train (b).
   - Confirm if the booking covers at least three consecutive nights (c).

2. **Evaluate conditions in order**:
   - **Condition a**: If true, select the hotel mapped to this condition (likely Qinglan Hotel based on HT-ht04-h05).
   - **Condition b**: If a is false, check if the final intercity leg is a train (true in this case). If true, select the hotel mapped to this condition (e.g., Songting Hotel if (b AND c) is true).
   - **Condition c**: If both a and b are false, check if the booking includes three consecutive nights (true here). If true, select the hotel mapped to this condition.

3. **Default selection**: If all conditions are false, use the default hotel (Hechuan Hotel).

## Cautions
- Ensure each of the six facts (a-f) is used exactly once across the three conditions.
- Arrival time comparisons must be in local time as specified.
- The default hotel is only used when all three conditions are explicitly false.
- If the first true condition is ambiguous (e.g., multiple conditions are true), prioritize the first in the ordered sequence.

Current observations and environment feedback always override this skill.