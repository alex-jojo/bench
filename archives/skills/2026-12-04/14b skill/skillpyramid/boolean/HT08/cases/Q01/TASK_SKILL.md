# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on business trip conditions (a-f) in a defined priority order.

## Possible Strategies
Evaluate conditions in strict order: a → b → c → default. Use the first true condition to determine the hotel selection. If all conditions are false, use the default Qinglan Hotel.

## Retrieved Lessons
- HT-ht08-h15: Select Songting Hotel when condition a (early meeting) is true.
- HT-ht08-h01: Select Yunbo Hotel when conditions b (train arrival) and d (late arrival) are both true.
- HT-ht08-h02: Select Songting Hotel when conditions a (early meeting) and e (first visit) are both true.

## Execution Checklist
1. **Check condition a**: 
   - Meeting starts strictly before 09:00 on the morning after check-in.
   - If true, select **Songting Hotel** immediately.

2. **If condition a is false**, check condition b:
   - Lead guest's final intercity leg is a train (not bus, flight, or car).
   - Arrival time is at or after 22:00 on the check-in date.
   - If both true, select **Yunbo Hotel**.

3. **If condition b is false**, check condition c:
   - Booking covers at least 3 consecutive nights.
   - If true, select **Hechuan Hotel**.

4. **If all conditions a, b, c are false**, use the default:
   - Select **Qinglan Hotel**.

## Cautions
- Strictly follow the condition evaluation order: a → b → c → default.
- For condition a, "strictly before 09:00" includes 08:59 but excludes 09:00 and later.
- For condition b, only trains (including high-speed) count; buses, flights, and cars are excluded.
- For condition d, arrival at or after 22:00 on the check-in date includes 22:00 and 00:20 the following day.

Current observations and environment feedback always override this skill.