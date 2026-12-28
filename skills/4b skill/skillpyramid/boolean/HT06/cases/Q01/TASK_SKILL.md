# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to meeting time, arrival, group size, and travel mode.

## Possible Strategies
1. **Evaluate conditions in order**: Check if condition a (meeting before 09:00), condition b (train arrival), or condition d (arrival after 22:00) is true. The first true condition determines the hotel.
2. **Use defaults if conditions fail**: If none of the conditions are true, use the default hotel.

## Retrieved Lessons
- **Condition b (train arrival)**: If true, the hotel is Yunbo Hotel (HT-ht06-h13).
- **Condition d (arrival after 22:00)**: If true, the hotel is Hechuan Hotel (HT-ht06-h16).
- **Condition a (meeting before 09:00)**: If true, the hotel is Qinglan Hotel (HT-ht06-h02).
- **Default**: If all conditions are false, use the default hotel (Songting Hotel).

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in. If true, select Qinglan Hotel.
2. **Check condition b**: Lead guest's final intercity leg is a train. If true, select Yunbo Hotel.
3. **Check condition d**: Hotel arrival is at or after 22:00. If true, select Hechuan Hotel.
4. **Default**: If none of the above conditions are true, select Songting Hotel.

## Cautions
- Ensure conditions are evaluated in order (a → b → d).
- Confirm arrival time and meeting time align with the cutoffs.
- Verify group size and first-time visit status.
- Current observations and environment feedback always override this skill.