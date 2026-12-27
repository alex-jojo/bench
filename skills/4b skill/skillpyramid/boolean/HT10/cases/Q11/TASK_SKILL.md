# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering meeting times, arrival methods, stay duration, and first visit status.

## Possible Strategies
1. **Check Meeting Time (Condition a):** If the meeting starts strictly before 09:00 on the morning after check-in, select the hotel associated with this condition.
2. **Check Arrival Method (Condition b):** If the lead guest arrives by train, select the hotel associated with this condition.
3. **Check Stay Duration (Condition c):** If the booking covers at least three consecutive nights, select the hotel associated with this condition.
4. **Default (Conditions d, e, f):** If none of the above conditions are met, apply the default hotel selection based on arrival time, first visit, and group size.

## Retrieved Lessons
- **Condition a (Meeting Time):** When a meeting starts before 09:00 on the day after check-in and the lead guest is visiting the city for the first time, the hotel is **Yunbo Hotel**.
- **Condition b (Train Arrival):** If the lead guest arrives by train and the arrival is after 22:00, the hotel is **Qinglan Hotel**.
- **Condition c (Stay Duration):** If the booking covers three or more consecutive nights, the hotel is **Qinglan Hotel**.
- **Default (First Visit):** If the lead guest is visiting the city for the first time and the group size is at least two, the hotel is **Songting Hotel**.

## Execution Checklist
1. **Check Meeting Time:** Verify if the meeting starts before 09:00 on the morning after check-in.
   - If true, select **Yunbo Hotel**.
2. **Check Arrival Method:** Verify if the lead guest arrives by train.
   - If true, check if arrival is after 22:00.
     - If true, select **Qinglan Hotel**.
3. **Check Stay Duration:** Verify if the booking covers at least three consecutive nights.
   - If true, select **Qinglan Hotel**.
4. **Default:** If none of the above conditions are met, check if the lead guest is visiting the city for the first time and the group size is at least two.
   - If true, select **Songting Hotel**.

## Cautions
- Ensure conditions are evaluated in order. The first true condition determines the hotel.
- Verify arrival time against the 22:00 cutoff for condition d.
- Confirm the lead guest is visiting the city for the first time (condition e) and group size (condition f) for the default.
- Current observations and environment feedback always override this skill.