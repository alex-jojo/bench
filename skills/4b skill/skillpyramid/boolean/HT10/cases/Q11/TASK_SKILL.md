# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating conditions related to arrival method, meeting times, and trip duration.

## Possible Strategies
Evaluate the conditions in order (a, b, c) to determine the first true condition. If none are true, use the default. The selection is based on the lead guest's travel details.

## Retrieved Lessons
- **Condition a (meeting before 09:00):** If the meeting starts before 09:00 on the day after check-in, the hotel is **Yunbo Hotel** (HT-ht10-h09).
- **Condition b (train arrival):** If the lead guest arrives by train, the hotel is **Yunbo Hotel** (HT-ht10-h18).
- **Default (arrival after 22:00):** If the arrival is after 22:00, the hotel is **Hechuan Hotel** (HT-ht10-h19).

## Execution Checklist
1. **Check condition a:** Is the meeting start time strictly before 09:00 on the day after check-in?  
   - In this case, the meeting is at 08:20, so **condition a is true**.
2. **Check condition b:** Is the lead guest arriving by train?  
   - Yes, the lead guest arrives by train, so **condition b is true**.
3. **Check condition c:** Does the trip cover at least three consecutive nights?  
   - The trip is 5 consecutive nights, so **condition c is true**.
4. **Evaluate order:** Conditions are checked in order (a → b → c). Since **condition a is true**, it takes precedence.
5. **Apply condition a:** Based on the meeting time, the hotel is **Yunbo Hotel**.

## Cautions
- Ensure the first true condition is evaluated first. Verify arrival method and meeting time against the conditions.
- If all conditions are false, prioritize the default based on arrival timing.
- Conflicting retrieved skills may exist, but the correct answer is determined by the first true condition in the evaluation order.