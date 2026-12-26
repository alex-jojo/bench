# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel selection under corporate policy based on structured conditions (a-f) and their prioritization.

## Possible Strategies
Evaluate conditions in order (a, b, d) based on trip details, using the first true condition to select the appropriate hotel from four options. If no conditions apply, use the default.

## Retrieved Lessons
- **hotel-selection-condition-evaluation**: Sequential evaluation of conditions to select hotel.
- **HT-ht02-h05**: When condition a (early meeting) is true, the hotel is Qinglan.
- **HT-ht02-h12**: When a, d, e are true, Songting is incorrect.
- **HT-ht02-h08**: When a, d, e are false, default hotel is used (not Songting).

## Execution Checklist
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel mapped to a (Qinglan Hotel based on HT-ht02-h05).
2. **If a is false, evaluate condition b**: Check if the final intercity leg is a train (high-speed or conventional). If true, select the hotel mapped to b (Yunbo Hotel inferred from HT-ht02-h11).
3. **If b is false, evaluate condition d**: Check if arrival is at or after 22:00 on the check-in date. If true, select the hotel mapped to d (Hechuan Hotel inferred from HT-ht02-h12).
4. **If none of a, b, d are true, use the default hotel**: Based on HT-ht02-h08, the default is likely Qinglan Hotel (but this requires explicit confirmation).

## Cautions
- The mapping between conditions and hotels is inferred from historical data and may not be explicitly defined in the task.
- The default hotel selection mechanism is ambiguous without explicit rules.
- Ensure the correct condition order (a → b → d) is followed strictly.
- Verify that the selected hotel aligns with the first true condition and does not conflict with historical feedback (e.g., Songting Hotel is ruled out in certain scenarios).

Current observations and environment feedback always override this skill.