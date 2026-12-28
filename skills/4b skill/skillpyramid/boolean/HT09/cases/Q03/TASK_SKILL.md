# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c, d, e, f) from the company's travel policy, prioritizing the earliest applicable rule.

## Possible Strategies
Evaluate conditions in order (a, b, c, d, e, f). The first true condition determines the hotel. If none are true, use the default (d).

## Retrieved Lessons
- HT-ht09-h01: Train arrival (b) → Hechuan Hotel
- HT-ht09-h18: Three consecutive nights (c) → Hechuan Hotel
- HT-ht09-h05: Arrival after 22:00 (d) → Songting Hotel
- YunboHotelSelector: Meeting time (a) → Yunbo Hotel
- HT-ht09-h06: First true condition rule
- HT-ht09-h19: Three consecutive nights (c) → Yunbo Hotel

## Execution Checklist
1. **Check condition a (meeting before 09:00):** False (meeting at 09:30)
2. **Check condition b (train arrival):** False (flight)
3. **Check condition c (three consecutive nights):** True (3 nights)
4. **Check condition d (arrival after 22:00):** True (23:00)
5. **Check condition e (first visit):** True (first time)
6. **Check condition f (multiple guests):** False (only one guest)

- **Condition c** is the first true condition, so apply the rule for three consecutive nights.
- Since **condition b** is false, use the rule for three consecutive nights (HT-ht09-h18).
- However, **condition d** is also true, but it is not evaluated because **condition c** is true and takes precedence.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f).
- Prioritize train arrival (b) over other rules if applicable.
- Confirm arrival time and meeting time against local schedules.
- If multiple conditions are true, the first one in the sequence determines the hotel.