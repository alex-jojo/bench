# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the first true condition (a, b, c, d, e, f) in the ordered evaluation. If none are true, use the default.

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f.
2. Use specific hotel selection rules for conditions a, b, c, d, e, f.
3. If a condition is true, select the corresponding hotel. If none are true, use the default.

## Retrieved Lessons
- HT-ht11-h13: Use Songting Hotel if condition a (meeting before 09:00) is true.
- HT-ht11-h20: Use Hechuan Hotel if condition b (train arrival) is true.
- HT-ht11-h06: Use Hechuan Hotel if condition c (three nights) or b (train arrival) is true.
- HT-ht11-h05: Use Hechuan Hotel if condition a is true and conditions c or b are also true.
- HT-ht11-h08: Use Hechuan Hotel if condition b (train arrival) is true.
- HT-ht11-h13: Use Songting Hotel for condition a, Hechuan Hotel for conditions c or b.

## Execution Checklist
1. **Condition a**: Check if the meeting starts before 09:00 on the day after check-in.  
   - Meeting is at 08:45 → **True**.  
   - Select **Songting Hotel**.

2. **Condition b**: Check if the final intercity leg is a train.  
   - Route is a flight → **False**.

3. **Condition c**: Check if the booking covers at least three nights.  
   - Trip is one night → **False**.

4. **Condition d**: Check if arrival is at or after 22:00 on check-in date.  
   - Arrival is at 00:20 on the day after check-in → **True**.  
   - However, this is not part of the three conditions, so it does not override condition a.

5. **Condition e**: Check if this is the lead guest's first visit.  
   - Lead guest has visited before → **False**.

6. **Condition f**: Check if at least two people are traveling.  
   - Only the lead guest is traveling → **False**.

## Cautions
- Ensure conditions are evaluated in strict order.  
- Confirm arrival time and meeting time against cutoffs.  
- Verify group size and first visit status.  
- If condition a is true, Songting Hotel is selected. If conditions c or b are true, Hechuan Hotel is selected.  
- Current observations and environment feedback always override this skill.