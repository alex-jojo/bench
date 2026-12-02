# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on the company's travel policy, considering meeting times, arrival methods, and stay duration.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. The first true condition dictates the hotel choice. Conditions are: a (meeting before 09:00), b (train arrival), c (three nights). If none are true, use the default.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: If true, the hotel is **Hechuan Hotel** (e.g., meeting at 08:30).
- **Condition b (train arrival)**: If true, the hotel is **Yunbo Hotel** (e.g., arrival by train).
- **Condition c (three nights)**: If true, the hotel is **Songting Hotel** (e.g., three-night stay).

## Execution Checklist
1. **Check Meeting Time (a)**: Is the first meeting strictly before 09:00 on the day after check-in? If true, select **Hechuan Hotel**.
2. **Check Arrival Method (b)**: Is the lead guest arriving by train? If true, select **Yunbo Hotel**.
3. **Check Stay Duration (c)**: Does the booking cover at least three consecutive nights? If true, select **Songting Hotel**.
4. **Default**: If none of the above, select **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c).
- Conflicts between retrieved skills may require further context.
- Current observations and environment feedback always override this skill.