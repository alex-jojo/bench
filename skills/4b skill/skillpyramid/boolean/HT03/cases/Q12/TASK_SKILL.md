# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating the trip's conditions.

## Possible Strategies
1. **Check Meeting Time (Condition a):** If the meeting starts before 09:00 on the morning after check-in, select Songting Hotel.
2. **Check Intercity Transport (Condition b):** If the lead guest's final intercity leg is a train, select Hechuan Hotel.
3. **Check Stay Duration (Condition c):** If the booking covers at least three consecutive nights, select Hechuan Hotel if the lead guest is visiting for the first time.
4. **Default:** If none of the above conditions apply, select the remaining hotel.

## Retrieved Lessons
- **Condition a (Meeting Time):** If the meeting starts before 09:00, select Songting Hotel (HT-ht03-h15).
- **Condition b (Train Arrival):** If the final intercity leg is a train, select Hechuan Hotel (train-arrival-hotel-selection).
- **Condition c (Stay Duration):** If the booking covers three nights and the lead guest is visiting for the first time, select Hechuan Hotel (HT-ht03-h16).

## Execution Checklist
1. **Evaluate Meeting Time:** Check if the meeting starts before 09:00 on the morning after check-in. If true, select Songting Hotel.
2. **Evaluate Intercity Transport:** Check if the final intercity leg is a train. If true, select Hechuan Hotel.
3. **Evaluate Stay Duration:** Check if the booking covers at least three consecutive nights and if the lead guest is visiting for the first time. If true, select Hechuan Hotel.
4. **Default:** If none of the above conditions apply, select the remaining hotel (Qinglan Hotel).

## Cautions
- Conditions must be evaluated in strict order. If multiple conditions are true, use the first applicable one.
- Ensure the arrival time and stay duration align with the policy's cutoffs (e.g., arrival after 22:00, three consecutive nights).
- The lead guest's first visit (condition e) only applies if the stay meets the three-night requirement.