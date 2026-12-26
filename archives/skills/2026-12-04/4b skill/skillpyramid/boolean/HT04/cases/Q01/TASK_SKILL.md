# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival method, meeting time, and stay duration.

## Possible Strategies
Evaluate the conditions a (meeting time), b (arrival method), and c (stay duration) in order. The first true condition determines the hotel selection. If none apply, use the default.

## Retrieved Lessons
- **Condition b (train arrival)**: When the lead guest arrives by train, the hotel is **Yunbo Hotel** (HT-ht04-h04).
- **Condition a (meeting time)**: If the meeting starts before 09:00, the hotel is **Hechuan Hotel** (HT-ht04-h06).
- **Condition d (arrival time)**: If the arrival is at or after 22:00, the default hotel is **Yunbo Hotel** (HT-ht04-h05).

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the day after check-in?  
   - In this case, the meeting is at 14:00, so **a is false**.
2. **Check condition b**: Is the lead guest's final intercity leg by train?  
   - The lead guest arrives by high-speed train, so **b is true**.
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - The trip is for one night, so **c is false**.
4. **Check condition d**: Is the arrival at or after 22:00 on the check-in date?  
   - The arrival is at 20:40, so **d is false**.

Since **condition b** is true, the hotel is **Yunbo Hotel**.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- Confirm arrival method (train) and meeting time (before 09:00) for condition b and a respectively.  
- Verify stay duration for condition c.  
- Current observations and environment feedback always override this skill.