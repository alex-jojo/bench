# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the company's travel policy by evaluating conditions a (meeting time), b (arrival method), and c (stay duration) in priority order. 

## Possible Strategies
1. **Check Condition a**: Determine if the meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel associated with condition a.
2. **Check Condition b**: If condition a is false, evaluate if the lead guest arrived via train (conventional passenger train). If true, select the hotel associated with condition b.
3. **Check Condition c**: If conditions a and b are false, verify if the booking covers three consecutive nights. If true, select the hotel associated with condition c.
4. **Default**: If all conditions are false, use the default hotel selection.

## Retrieved Lessons
- **Condition b (Train Arrival)**: When the lead guest arrives by a conventional passenger train and condition a is false, select **Songting Hotel** (HT-ht12-h15).
- **Condition c (Three-Night Stay)**: If condition c is the first true condition after a and b, select **Songting Hotel** (HT-ht12-h19).
- **Condition a (Early Meeting)**: Exclude **Songting Hotel** only when condition a is true (HT-ht12-h17).

## Execution Checklist
1. **Verify Condition a**: The meeting starts at 09:00, which is not strictly before 09:00 → **False**.
2. **Verify Condition b**: The lead guest arrives by a conventional passenger train → **True**.
3. **Verify Condition c**: The booking covers 3 consecutive nights → **True** (but condition b is prioritized).
4. **Decision**: Since condition b is the first true condition, select **Songting Hotel** (HT-ht12-h15).

## Cautions
- Ensure conditions are evaluated in the **a → b → c** priority order.
- Confirm the lead guest's arrival method (train) and meeting time (09:00) to avoid misapplication of conditions.
- Exclude **Songting Hotel** only if condition a is true, which it is not in this case.

Current observations and environment feedback always override this skill.