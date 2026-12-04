# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined conditions (a, c, d, e, b, f) in a fixed priority order to determine the appropriate contract hotel, with fallback to a default option if no conditions are met.

## Possible Strategies
1. Parse trip details into the six defined facts (a-f).
2. Construct three conditions using the facts, ensuring each fact is used exactly once.
3. Evaluate conditions in order (a > c > d > e > b > f).
4. Select the hotel associated with the first true condition or the default.

## Retrieved Lessons
- **hotel-selection-condition-evaluator**: Provides a hierarchical evaluation framework for conditions.
- **hotel-selection-condition-framework**: Defines ordered condition evaluation (a > c > d > e > b > f).
- **HT-ht05-h12**: Maps conditions to hotels, noting that the default (Yunbo Hotel) applies when no conditions are met.
- **HT-ht05-h08**: Evaluates arrival time and nights, showing that conditions involving c (3+ nights) and b (train) map to specific hotels.
- **HT-ht05-h09**: Handles meeting time checks, emphasizing that the first true condition determines the hotel.

## Execution Checklist
1. **Parse Trip Details**:
   - a: Meeting starts strictly before 09:00 on the morning after check-in (false in this case).
   - c: Booking covers at least three consecutive nights (true).
   - d: Arrival at or after 22:00 on check-in date (true).
   - e: Lead guest's first visit to the city (false).
   - b: Final intercity leg is a train (false, as arrival is by coach).
   - f: At least two people on the trip (true).

2. **Construct Conditions**:
   - Condition 1: a (false).
   - Condition 2: c (true).
   - Condition 3: d (true).

3. **Evaluate Conditions in Order**:
   - Condition 1 (a) is false.
   - Condition 2 (c) is true → Select the hotel mapped to this condition.

4. **Select Hotel**:
   - Based on retrieved skills, condition c (3+ nights) maps to **Hechuan Hotel**.

5. **Default Fallback**:
   - If all conditions were false, the default (Yunbo Hotel) would be used.

## Cautions
- Ensure each of the six facts is used exactly once across the conditions.
- The default (Yunbo Hotel) is only used when all conditions are false.
- Time comparisons must use local destination time.
- Arrival time cutoff is strictly 22:00 on the check-in date.

Current observations and environment feedback always override this skill.