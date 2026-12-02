# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation, and meeting schedules.

## Possible Strategies
Evaluate conditions in order: a (meeting time), b (transportation type), c (stay duration), and d (arrival time). The first true condition dictates the hotel, otherwise default to the fourth option.

## Retrieved Lessons
- If condition a (meeting before 09:00) is true, the hotel is **Songting Hotel** (HT-ht07-h13, HT-ht07-h02).
- If condition d (arrival after 22:00) is true, the hotel is **Yunbo Hotel** (HT-ht07-h15).
- If condition b (train arrival) and d (arrival after 22:00) are both true, the hotel is **Hechuan Hotel** (HT-ht07-h14).
- If none of the conditions apply, the default is **Qinglan Hotel** (HT-ht07-h02).

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in. If true, select **Songting Hotel**.
2. **Check condition b**: Final intercity leg is a train. If true, evaluate condition d (arrival after 22:00). If true, select **Hechuan Hotel**.
3. **Check condition c**: Booking covers at least three consecutive nights. If true, evaluate condition d (arrival after 22:00). If true, select **Yunbo Hotel**.
4. **Check condition d**: Hotel arrival is at or after 22:00 on the check-in date. If true, select **Yunbo Hotel**.
5. **Default**: If none of the conditions apply, select **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in strict order. Conflicting skills may require re-evaluation of facts.
- The initial observation indicates that the meeting starts at 08:59, which satisfies condition a (true), overriding other conditions. This maps to **Songting Hotel**.
- If the arrival time is before 22:00 (condition d false), the decision falls back to condition a or c.
- Feedback always overrides the skill; adjust based on environment responses.