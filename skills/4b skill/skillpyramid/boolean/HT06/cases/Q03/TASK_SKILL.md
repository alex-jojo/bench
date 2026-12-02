# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering the lead guest's travel method, arrival time, meeting schedule, and trip duration.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting time), b (train arrival), and c (trip duration) sequentially. The first true condition determines the hotel.
2. **Prioritize Train Arrival**: If the lead guest arrives by train (condition b is true), select Yunbo Hotel as per the policy.
3. **Check Arrival Time**: If arrival is after 22:00 (condition d is true), prioritize hotels with flexible check-in times.
4. **Default Rule**: If none of the conditions are true, use the default hotel selection based on the lead guest's first visit status (e) or group size (f).

## Retrieved Lessons
- **HT-ht06-h04**: Train arrival (b = true) directly maps to Yunbo Hotel.
- **HT-ht06-h05**: Meeting time (a = true) triggers Yunbo Hotel, but this case does not apply as a is false.
- **HT-ht06-h09**: Arrival after 22:00 (d = true) may override other conditions, but in this case, condition b takes precedence.
- **HT-ht06-h10**: Train arrival (b = true) maps to Qinglan Hotel, but this conflicts with HT-ht06-h04. The correct mapping is determined by the first true condition (b).

## Execution Checklist
1. **Check Condition a**: Is the meeting strictly before 09:00 on the morning after check-in?  
   - **False** (meeting at 09:10).
2. **Check Condition b**: Is the lead guest arriving by train?  
   - **True** (intercity train arrival).
3. **Check Condition c**: Does the booking cover at least three consecutive nights?  
   - **True** (5 consecutive nights).
4. **Check Condition d**: Is the arrival at or after 22:00 on the check-in date?  
   - **True** (23:10 arrival).
5. **Apply First True Condition**: Since condition b is true, select Yunbo Hotel.
6. **Verify Group Size (f)**: At least two people on the trip?  
   - **False** (lead guest is alone).

## Cautions
- **Condition Order**: Always evaluate conditions in the specified order (a → b → c). Even if multiple conditions are true, the first one determines the hotel.
- **Arrival Time Interpretation**: Ensure local time is correctly considered for arrival and meeting times.
- **Policy Conflicts**: If conditions b and d are both true, prioritize condition b as it is evaluated first.
- **First Visit Status (e)**: This is true but does not override condition b in this scenario.

Current observations and environment feedback always override this skill.