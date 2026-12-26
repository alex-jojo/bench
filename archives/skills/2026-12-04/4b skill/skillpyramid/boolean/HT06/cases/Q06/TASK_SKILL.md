# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering conditions related to arrival time, meeting schedule, transportation method, and group size.

## Possible Strategies
1. Evaluate the three conditions in order (a, b, c) to determine the hotel.
2. If none of the conditions are true, use the default rule based on the remaining facts (d, e, f).
3. Use the first true condition to select the hotel, as per the defined rules.

## Retrieved Lessons
- When condition **a** (meeting starts before 09:00 on the morning after check-in) is true, the hotel is determined by **Yunbo Hotel** (HT-ht06-h05).
- If the lead guest's intercity leg is by train (**b** is true), the required hotel is **Yunbo Hotel** (HT-ht06-h11).
- If the arrival time is at or after 22:00 on the check-in date (**d** is true), and the lead guest is not visiting for the first time (**e** is false), the hotel is selected based on group size (**f** is true).

## Execution Checklist
1. **Check condition a**: If the meeting starts before 09:00 on the morning after check-in (e.g., 08:20), then select **Yunbo Hotel**.
2. **Check condition b**: If the lead guest arrives by train, select **Yunbo Hotel**.
3. **Check condition c**: If the booking covers at least three consecutive nights, select the hotel based on the arrival time and other factors.
4. **Default rule**: If all three conditions (a, b, c) are false, use the default rule based on arrival time (d), first visit (e), and group size (f).

## Cautions
- Ensure the meeting time is strictly before 09:00 on the day after check-in for condition a.
- Verify that the transportation method (train, car, etc.) correctly determines condition b.
- Confirm the number of nights and group size for conditions c and f.
- Current observations and environment feedback always override this skill.