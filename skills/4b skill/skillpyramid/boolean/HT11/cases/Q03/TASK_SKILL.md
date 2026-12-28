# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy by evaluating trip conditions in order.

## Possible Strategies
1. Evaluate condition a (meeting before 09:00) first. If true, check if conditions c (3 nights) or b (train arrival) are also true. If not, use the default.
2. If a is false, evaluate condition b (train arrival). If true, use Hechuan Hotel.
3. If b is false, evaluate condition c (3 nights). If true, use Hechuan Hotel.
4. If none of the above, use the default (Hechuan Hotel).

## Retrieved Lessons
- HT-ht11-h05: Condition a (meeting before 09:00) takes precedence. If a is true and conditions c or b are false, use the default.
- HT-ht11-h06: Condition b (train arrival) or c (3 nights) directly select Hechuan Hotel.
- HT-ht11-h12: Conditions are evaluated in order (a → b → c → d). The first true condition determines the hotel.

## Execution Checklist
- **Check condition a**: Meeting starts at 08:20 (before 09:00) → **true**.
- **Check conditions c and b**: 
  - c (3 nights): 2 nights → **false**.
  - b (train arrival): Arrived by car → **false**.
- **Use the default**: Since a is true but c/b are false, default to Hechuan Hotel.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d).
- Arrival time (23:10) meets condition d (after 22:00), but d is not part of the primary conditions.
- Ensure the lead guest's first visit status (e) and group size (f) are correctly interpreted, though they are not directly relevant here.
- The default is Hechuan Hotel, as per the problem's structure and retrieved skills.

Current observations and environment feedback always override this skill.