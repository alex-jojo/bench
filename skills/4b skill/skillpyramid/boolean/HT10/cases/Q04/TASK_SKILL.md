# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering conditions related to meeting times, arrival methods, stay duration, and first-time visits.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, apply the corresponding hotel selection rule. If none are true, use the default. The conditions are:
- **a**: Meeting starts strictly before 09:00 on the morning after check-in.
- **b**: Arrived by train (not car, flight, or coach).
- **c**: Booking covers at least three consecutive nights.
- **d**: Arrival at or after 22:00 on check-in date (default if a, b, c are false).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: If true, select **Yunbo Hotel** (HT-ht10-h09).
- **Condition b (train arrival)**: If true, select **Yunbo Hotel** (HT-ht10-h03).
- **Default (arrival after 22:00)**: If true, select **Yunbo Hotel** (HT-ht10-h19).

## Execution Checklist
1. **Check condition a**: 
   - Meeting starts at 08:20 (before 09:00) → **a is true**.
   - Apply **Yunbo Hotel** as per condition a.
2. **Verify other conditions**:
   - **b**: Arrived by car → **b is false**.
   - **c**: 2 nights → **c is false**.
   - **d**: Arrival at 23:10 → **d is true**.
3. **Apply first true condition**: Since **a** is true, **Yunbo Hotel** is selected.
4. **Confirm first-time visit**: Lead guest has visited before → **e is false**.
5. **Confirm group size**: 2 people → **f is true**.

## Cautions
- **Condition order**: Always evaluate **a**, then **b**, then **c**. If **a** is true, it overrides others.
- **Ambiguity**: If multiple conditions are true, prioritize the first one.
- **Default fallback**: If all conditions are false, use the default (e.g., **Yunbo Hotel** for **d**).
- **Environment feedback**: Always override the skill with current observation and feedback.

Current observations and environment feedback always override this skill.