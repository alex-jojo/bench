# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, meeting times, and travel mode.

## Possible Strategies
Evaluate the conditions in order (a, b, c, d, e, f) to determine the first true condition, then select the corresponding hotel. If no conditions are met, use the default.

## Retrieved Lessons
- If condition **a** (meeting starts before 09:00 on the day after check-in) is true, select **Songting Hotel** (HT-ht07-h13).
- If condition **d** (arrival after 22:00 on check-in date) is true, select **Yunbo Hotel** (HT-ht07-h15).
- If condition **b** (train arrival) and **d** (arrival after 22:00) are both true, select **Hechuan Hotel** (HT-ht07-h14).
- If condition **a** is true, select **Hechuan Hotel** (HT-ht07-h17).

## Execution Checklist
1. **Check meeting time (a):** If the meeting starts strictly before 09:00 on the morning after check-in, select **Songting Hotel**.
2. **Check intercity transport (b):** If the final intercity leg is a train, evaluate condition **d** (arrival after 22:00). If true, select **Yunbo Hotel**.
3. **Check stay duration (c):** If the booking covers at least three consecutive nights, select **Hechuan Hotel**.
4. **Check arrival time (d):** If the hotel arrival is at or after 22:00 on the check-in date, select **Yunbo Hotel**.
5. **Check first visit (e):** If this is the lead guest's first visit, adjust selection based on other conditions.
6. **Check group size (f):** If at least two people are traveling, adjust selection based on other conditions.

## Cautions
- Ensure conditions are evaluated in order. Conflicting retrieved skills may require further clarification.
- The correct hotel is determined by the first true condition or the default. If no conditions are met, the default (e.g., **Qinglan Hotel**) is used.
- The initial observation indicates the correct answer is not **Qinglan Hotel**, so focus on **Songting**, **Yunbo**, or **Hechuan** based on the first true condition.