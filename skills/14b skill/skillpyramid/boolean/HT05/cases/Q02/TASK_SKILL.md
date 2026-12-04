# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on six predefined conditions (a-f) evaluated in a fixed priority order, with a fallback to a default hotel if no conditions are met.

## Possible Strategies
Evaluate the six conditions (a-f) in the order: a > c > d > e > b > f. Use the first true condition to select the hotel. If no conditions are met, use the default hotel.

## Retrieved Lessons
- **hotel-selection-condition-framework**: Evaluates conditions in a strict order (a > c > d > e > b > f) to determine the appropriate hotel.
- **HT-ht05-h17**: If condition `a` (meeting starts before 09:00) is true, select **Yunbo Hotel**.
- **HT-ht05-h12**: If conditions `a`, `c`, and `d` are false, and `e` is false but `b` and `f` are true, the default hotel is used (typically **Yunbo Hotel** in examples).

## Execution Checklist
1. **Parse the Trip Itinerary**:
   - Check if the first meeting starts strictly before 09:00 on the morning after check-in (Condition `a`).
   - Check if the booking covers at least three consecutive nights (Condition `c`).
   - Check if the arrival time is at or after 22:00 on the check-in date (Condition `d`).
   - Check if this is the lead guest’s first visit to the destination (Condition `e`).
   - Check if the final intercity leg is a train (Condition `b`).
   - Check if at least two people are on the trip (Condition `f`).

2. **Evaluate Conditions in Order**:
   - **a**: Meeting starts before 09:00 → **False** (meeting at 09:30).
   - **c**: Three consecutive nights → **False** (stay is one night).
   - **d**: Arrival at or after 22:00 → **False** (arrival at 19:30).
   - **e**: First visit → **False** (guest has visited before).
   - **b**: Train as final leg → **True** (high-speed train used).
   - **f**: At least two people → **False** (only the lead guest travels).

3. **Select Hotel Based on Conditions**:
   - **Condition `b` is true** (train arrival), but **Condition `f` is false** (only one person).
   - Since no conditions are met (a, c, d, e, f are false), the **default hotel** is selected.
   - Based on examples (e.g., HT-ht05-h12), the **default hotel is typically Qinglan Hotel**.

## Cautions
- Ensure all six facts (a-f) are uniquely mapped to the three conditions in the instance.
- Verify the order of condition evaluation as specified in the task (a > c > d > e > b > f).
- Confirm the default hotel mapping when all conditions are false (typically Qinglan Hotel in examples).
- If the final intercity leg is a train (`b` is true), but other conditions are false, the default hotel is used unless `f` is also true.

Current observations and environment feedback always override this skill.