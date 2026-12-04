# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on company policy conditions (a, c, d) and fallback to Qinglan Hotel if all conditions are false.

## Possible Strategies
Evaluate conditions in order: a (early meeting), c (three-night stay), d (late arrival). Select hotel per first true condition. If all false, use default Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h13: Select Songting Hotel if condition a (early meeting) is true.
- HT-ht07-h16: Select Qinglan Hotel if condition c (three-night stay) is true.
- HT-ht07-h08: Fallback to Qinglan Hotel when a, b, c are all false.

## Execution Checklist
1. **Check condition a**: Is the first meeting on the day after check-in strictly before 09:00? 
   - For this trip: Meeting starts at 08:59 → **a is true** → Select **Songting Hotel**.
2. **If a is false**, check condition c: Is the booking for at least three consecutive nights?
   - For this trip: 3 consecutive nights → **c is true** → Select **Qinglan Hotel**.
3. **If a and c are false**, check condition d: Is arrival at or after 22:00 on check-in date?
   - For this trip: Arrival at 21:59 → **d is false**.
4. **If all conditions a, c, d are false**, use default **Qinglan Hotel**.

## Cautions
- Ensure condition evaluation order is strictly a → c → d.
- Verify arrival time is in local destination time.
- Confirm meeting time is on the morning after check-in.
- Default to Qinglan Hotel only when all three conditions are explicitly false.

Current observations and environment feedback always override this skill.