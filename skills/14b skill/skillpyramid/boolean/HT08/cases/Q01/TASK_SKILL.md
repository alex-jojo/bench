# Hotel Selection for Business Trip

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate hotel for a business trip based on company policy conditions involving arrival time, travel method, and meeting schedules.

## Possible Strategies
Evaluate three ordered conditions using trip facts (arrival time, travel method, meeting time, etc.) to select the appropriate hotel from four options. Use the first true condition; default if all are false.

## Retrieved Lessons
- HT-ht08-h13: If condition a is false and condition b (train arrival) is true, select Hechuan Hotel.
- HT-ht08-h16: If condition a (meeting before 09:00) is true, condition b (train arrival) is true, and condition d (arrival after 22:00) is true, select Qinglan Hotel.
- evaluate-condition-a-check: Verify if a meeting starts strictly before 09:00 on the morning after check-in.

## Execution Checklist
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the morning after check-in. Use the `evaluate-condition-a-check` skill for this.
   - Meeting time is 08:30 (local time), so condition a is **true**.
2. **Check if condition a is true**: If true, proceed to evaluate other conditions.
   - Since condition a is true, the first condition is met.
3. **Evaluate Condition b**: Check if the lead guest's final intercity leg is a train (not bus, flight, or car).
   - Arrival is by high-speed train, so condition b is **true**.
4. **Evaluate Condition d**: Check if arrival is at or after 22:00 on check-in date.
   - Arrival is at 19:30, so condition d is **false**.
5. **Apply Hotel Selection Logic**:
   - If condition a is true, condition b is true, and condition d is true, select Qinglan Hotel (HT-ht08-h16).
   - If condition a is true but condition d is false, check if other conditions apply. Since none of the retrieved conditions map to this scenario, proceed to the default.
6. **Default Hotel**: If all conditions are false or no specific rule applies, select Hechuan Hotel (HT-ht08-h10).

## Cautions
- Ensure condition evaluation order is strictly followed: a first, then b, then c and d.
- Verify arrival time cutoff (22:00) for condition d.
- Confirm train vs. other travel methods for condition b.
- If condition a is true but no specific rule applies, the default (Hechuan Hotel) is used.

Current observations and environment feedback always override this skill.