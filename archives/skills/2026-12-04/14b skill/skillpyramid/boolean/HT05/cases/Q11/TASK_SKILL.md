# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined conditions (a, c, d, e, b, f) in a fixed priority order to determine the appropriate contract hotel, with fallback to a default option if no conditions are met.

## Possible Strategies
Evaluate conditions in the order a > c > d > e > b > f. Use the first true condition to select the corresponding hotel. If no conditions are met, apply the default hotel selection rule.

## Retrieved Lessons
- hotel-selection-condition-evaluator: Hierarchical condition evaluation framework
- HT-ht05-h12: Provisional hotel selection logic with priority ordering
- hotel-selection-condition-framework: Ordered condition evaluation methodology

## Execution Checklist
1. **Parse Trip Details**: Extract facts (a-f) from the itinerary:
   - a: Meeting starts strictly before 09:00 on the day after check-in (false in this case)
   - c: Booking covers at least three consecutive nights (true)
   - d: Arrival at or after 22:00 on the check-in date (true)
   - e: Lead guest's first visit to the destination (true)
   - b: Final intercity leg is a train (false, intercity coach)
   - f: At least two people on the trip (true)

2. **Evaluate Conditions in Order**:
   - **a**: False (meeting at 09:00)
   - **c**: True (3 consecutive nights)
   - **d**: True (arrival at 22:00)
   - **e**: True (first visit)
   - **b**: False (intercity coach)
   - **f**: True (2 travelers)

3. **Map First True Condition to Hotel**:
   - Based on retrieved skills (e.g., HT-ht05-h08), if **c** is true (3 nights), select **Hechuan Hotel**.
   - If **e** and **f** are true (first visit + 2 travelers), select **Songting Hotel**.
   - If **d** is true (arrival at 22:00), select **Hechuan Hotel** (as per HT-ht05-h08).
   - If no conditions apply, default to **Yunbo Hotel**.

4. **Select Hotel**:
   - The first true condition is **c** (3 nights), which maps to **Hechuan Hotel**.

## Cautions
- Ensure conditions are evaluated in strict priority order (a > c > d > e > b > f).
- Verify that arrival time (22:00) is interpreted correctly as meeting the cutoff.
- Confirm intercity transport type (coach vs. train) affects condition **b**.
- If no conditions are met, default to **Yunbo Hotel**.

Current observations and environment feedback always override this skill.