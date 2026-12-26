# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate sequential conditions (a-f) in order to select a contract hotel for a business trip, using the first true condition's mapping or default to Qinglan Hotel if all conditions are false.

## Possible Strategies
Evaluate conditions in the predefined order (a → f), checking for the first true condition. Use the hotel mapped to that condition. If all conditions are false, use Qinglan Hotel as the default.

## Retrieved Lessons
- **hotel-selection-abstract-framework**: Evaluates sequential conditions (a-f) to select a hotel, using the first true condition's mapping or default to Qinglan Hotel.
- **HT-ht11-abstract-decision-tree**: Provides the decision framework for hotel selection based on multiple conditions.
- **HT-ht11-h19**: If condition a (meeting before 09:00) is true, select Songting Hotel.
- **HT-ht11-h09**: If condition a AND d (early meeting and late arrival) are true, select Yunbo Hotel.
- **HT-ht11-h06**: If condition b AND c (train and 3+ nights) are true, select Hechuan Hotel.

## Execution Checklist
1. **Parse trip details**:
   - Check-in date, arrival time, meeting schedule, intercity travel method, stay duration, and group size.
2. **Evaluate conditions in order**:
   - **Condition a**: Meeting starts strictly before 09:00 on the morning after check-in. *In this case: true (08:30).*
   - **Condition b**: Lead guest's final intercity leg is a train. *In this case: true (high-speed train).*
   - **Condition c**: Booking covers at least three consecutive nights. *In this case: true (3 nights).*
   - **Condition d**: Arrival at or after 22:00 on check-in date. *In this case: false (19:30).*
   - **Condition e**: Lead guest's first visit. *In this case: true.*
   - **Condition f**: At least two people on the trip. *In this case: true (2 travelers).*
3. **Select first true condition**:
   - If **a** is true, select **Songting Hotel** (as per HT-ht11-h19).
   - If **a** is false, check **b AND c** (train and 3+ nights) → select **Hechuan Hotel** (HT-ht11-h06).
   - If **b AND c** is false, check **a AND d** (early meeting and late arrival) → select **Yunbo Hotel** (HT-ht11-h09).
4. **Fallback to default**: If all conditions are false, select **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in the correct order (a → f).
- Verify that all six facts (a-f) are accounted for exactly once across conditions.
- Confirm the default mapping to Qinglan Hotel is correctly applied when no conditions are met.
- Avoid assuming condition mappings not explicitly supported by retrieved skills (e.g., d alone may not map to a hotel without additional context).

Current observations and environment feedback always override this skill.