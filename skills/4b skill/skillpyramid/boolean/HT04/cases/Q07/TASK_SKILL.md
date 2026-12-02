# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering conditions related to meeting time, arrival method, and stay duration.

## Possible Strategies
Evaluate conditions a (meeting time), b (intercity transport), and c (stay duration) in order. Use the first true condition to determine the hotel. If all are false, use the default. 

## Retrieved Lessons
- **HT-ht04-h06**: When the first meeting starts strictly before 09:00 on the day after check-in (condition a is true), the required hotel is **Hechuan Hotel**.
- **HT-ht04-h04**: When the lead guest arrives by train (condition b is true), the hotel is **Yunbo Hotel**.
- **HT-ht04-h05**: If the arrival is after 22:00 (condition d is true) and the meeting is before 09:00 (condition a is true), the default (Yunbo Hotel) is used.

## Execution Checklist
1. **Check meeting time**: The meeting starts at 08:45 on the day after check-in, which is before 09:00. **Condition a is true**.
2. **Check intercity transport**: The lead guest arrives by flight, so **condition b is false**.
3. **Check stay duration**: The trip covers one night, so **condition c is false**.
4. **Use the first true condition**: Since **a is true**, the hotel is determined by condition a.

## Cautions
- Ensure conditions are evaluated in order (a → b → c → default).
- Correctly interpret arrival method (flight → b is false) and meeting time (08:45 → a is true).
- The default (fourth option) is used only if all three conditions are false. In this case, a is true, so the default is not applicable.

Current observations and environment feedback always override this skill.