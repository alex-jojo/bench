# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions derived from trip facts (a-f) to select the correct hotel from four options (Songting, Yunbo, Hechuan, Qinglan), using the first true condition or a default if all fail.

## Possible Strategies
1. **Parse trip facts** into condition parameters (a-f) using the task's definitions.
2. **Evaluate conditions sequentially** (a, b, c, d, e, f) with logical operators, prioritizing the first true condition.
3. **Map the first true condition** to its corresponding hotel based on predefined rules.
4. **Fallback to default** if all conditions are explicitly false.

## Retrieved Lessons
- **hotel-selection-condition-evaluation**: Conditions must be evaluated in strict order (a > b > c > d > e > f), with the first true condition dictating the hotel selection. If all are false, use the default.
- **HT-ht02-h08**: When a (early meeting), d (arrival after 22:00), and e (first visit) are all false, the default hotel is selected, and Songting Hotel is explicitly ruled out.
- **HT-ht02-h05**: If condition **a** (meeting before 09:00) is true, **Qinglan Hotel** is the correct selection. This condition takes precedence over others.
- **HT-ht02-h12**: If **a**, **d**, and **e** are all true, **Songting Hotel** is invalid, and the correct hotel must be determined from the remaining options.

## Execution Checklist
1. **Parse trip facts**:
   - **a**: Meeting starts strictly before 09:00 on the morning after check-in (false in this case).
   - **b**: Lead guest's final intercity leg is a train (false; intercity coach used).
   - **c**: Booking covers at least three consecutive nights (true).
   - **d**: Arrival at or after 22:00 on the check-in date (true; arrival at 22:00).
   - **e**: Lead guest’s first visit to the city (false; prior visit).
   - **f**: At least two people on the trip (true).

2. **Evaluate conditions in order**:
   - **Condition 1 (a)**: False (meeting at 09:00).
   - **Condition 2 (d AND c)**: True (arrival at 22:00 and 3 nights).
   - **Condition 3 (f AND e)**: False (e is false).

3. **Map the first true condition** to a hotel:
   - **Condition 2 (d AND c)** is true. Based on retrieved skills, this combination (arrival after 22:00 + 3 nights) maps to **Hechuan Hotel** (as Songting is ruled out in similar scenarios).

4. **Fallback to default**:
   - Not required since a condition is true.

## Cautions
- Ensure **condition parameters are correctly mapped** to trip facts (e.g., intercity coach ≠ train for condition b).
- **Default hotel selection** is only used when all three conditions are explicitly false.
- **Interpreting arrival times** strictly: 22:00 on check-in date is valid for condition d.
- **Do not assume hotel mappings** from prior submissions (e.g., Qinglan was incorrect in HT-ht02-h08).

Current observations and environment feedback always override this skill.