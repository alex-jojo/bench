# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on the company's travel policy, evaluating specific conditions in order.

## Possible Strategies
Evaluate the three conditions (a, b, c) in sequence. If none are true, use the default. The conditions are checked for their respective facts, and the first true condition determines the hotel. The default is used when all conditions are false.

## Retrieved Lessons
- **HT-ht07-h15**: When the hotel arrival is at or after 22:00 on the check-in date (condition d is true), the contract hotel is **Yunbo Hotel**.
- **HT-ht07-h13**: If condition **a** (meeting starts before 09:00) is true, the hotel is **Songting Hotel**.
- **HT-ht07-h14**: When the intercity leg is a train (b = true) and the hotel arrival is at or after 22:00 (d = true), the required hotel is **Hechuan Hotel**.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - **False** (meeting at 09:10).
2. **Check condition b**: Final intercity leg is a train.  
   - **False** (arrival by car).
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - **False** (2 consecutive nights).
4. **Check condition d**: Arrival at or after 22:00 on the check-in date.  
   - **True** (arrival at 23:10).
5. **Apply condition d**: Since d is true, select **Yunbo Hotel**.

## Cautions
- Ensure all facts are correctly applied to the conditions. The default may be determined by other factors not covered by the three conditions.
- The arrival time is critical for condition d. If the arrival is before 22:00, the hotel selection may depend on other conditions (e.g., c or e/f).
- The lead guest's first visit (e = true) and solo travel (f = false) are factors but do not override condition d in this case.
- Always verify arrival time and transport type against the cutoffs.
Current observations and environment feedback always override this skill.