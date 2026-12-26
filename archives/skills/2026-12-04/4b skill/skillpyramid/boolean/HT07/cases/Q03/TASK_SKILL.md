# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating specific conditions related to meeting times, transportation, stay duration, and arrival times.

## Possible Strategies
1. Evaluate the three conditions (a, b, c) in order of priority.
2. If none of the three conditions are true, use the default option.
3. Use the first true condition to determine the hotel selection.
4. Consider the arrival time (d), first visit (e), and group size (f) when conditions are false.

## Retrieved Lessons
- **Condition a (meeting time):** If the meeting starts before 09:00 on the day after check-in, the hotel is **Songting Hotel** (HT-ht07-h02, HT-ht07-h08).
- **Condition d (arrival time):** If the arrival is at or after 22:00 on the check-in date, the hotel is **Yunbo Hotel** (HT-ht07-h15).
- **Condition b (transport type):** If the final intercity leg is a train, the hotel is **Yunbo Hotel** (HT-ht07-h07).
- **Condition c (stay duration):** If the booking covers three consecutive nights, the hotel is **Hechuan Hotel** (HT-ht07-h13).
- **Default:** If all conditions are false, the hotel is determined by the remaining facts (d, e, f).

## Execution Checklist
1. **Check meeting time (a):** Is the meeting strictly before 09:00 on the morning after check-in?
   - **False** (meeting at 09:10).
2. **Check intercity transport (b):** Is the final leg a train?
   - **False** (arrived by car).
3. **Check stay duration (c):** Does the booking cover at least three consecutive nights?
   - **False** (only two nights).
4. **Check arrival time (d):** Is the arrival at or after 22:00 on the check-in date?
   - **True** (arrival at 23:10).
5. **Check first visit (e):** Has the lead guest visited the city before?
   - **True** (visited before).
6. **Check group size (f):** Are at least two people on the trip?
   - **False** (only the lead guest).

## Cautions
- Ensure all conditions are evaluated in order (a → b → c → default).
- Prioritize arrival time (d) when it is true, as it overrides other conditions.
- If the default is used, consider the remaining facts (d, e, f) to determine the hotel.
- The correct hotel is determined by the first true condition or the default, based on the company's policy.