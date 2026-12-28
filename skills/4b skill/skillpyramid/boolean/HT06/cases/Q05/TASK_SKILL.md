# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation method, meeting times, and group size.

## Possible Strategies
1. **Check Meeting Time (Condition a):** If the meeting starts before 09:00 on the day after check-in, use this condition.
2. **Check Transportation Method (Condition b):** If the lead guest arrives by train, use this condition.
3. **Check Stay Duration (Condition c):** If the booking covers at least three consecutive nights, use this condition.
4. **Check Arrival Time (Condition d):** If the arrival is at or after 22:00, use this condition.
5. **Check First Visit (Condition e):** If this is the lead guest's first visit, use this condition.
6. **Check Group Size (Condition f):** If at least two people are on the trip, use this condition.

## Retrieved Lessons
- **Condition b (Train Arrival):** If the lead guest arrives by train, the hotel is determined by the train's arrival time.
- **Condition d (Arrival Time):** If the arrival is at or after 22:00, the hotel is determined by this condition.
- **Condition a (Meeting Time):** If the meeting starts before 09:00, the hotel is determined by this condition.

## Execution Checklist
1. **Check Meeting Time (a):** The meeting starts at 08:20, which is before 09:00. This condition is true.
2. **Check Transportation Method (b):** The lead guest arrives by train. This condition is true.
3. **Check Stay Duration (c):** The trip is 5 nights, so this condition is true.
4. **Check Arrival Time (d):** The arrival is at 23:10, which is after 22:00. This condition is true.
5. **Check First Visit (e):** The lead guest has visited the city before. This condition is false.
6. **Check Group Size (f):** The trip includes two people. This condition is true.

## Cautions
- Conditions must be evaluated in strict order. The first true condition determines the hotel.
- Arrival time and transportation method have priority over other factors.
- Ensure all facts are correctly applied. If the first true condition is a (meeting time), the hotel is determined by this condition. However, if the feedback indicates that the hotel is not Songting, the correct answer may be determined by another condition, such as arrival time (d) or group size (f).
Current observations and environment feedback always override this skill.