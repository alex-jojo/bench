# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating specific conditions in order.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the morning after check-in. If true, select the hotel associated with this condition.
2. **Evaluate Condition b**: If condition a is false, check if the lead guest's final intercity leg is a train (not bus, flight, or car). If true, select the hotel associated with this condition.
3. **Evaluate Condition c**: If conditions a and b are false, check if the booking covers at least three consecutive nights. If true, select the hotel associated with this condition.
4. **Default**: If none of the above conditions are true, use the default hotel selection rule.

## Retrieved Lessons
- **Condition a (meeting time)**: When a meeting starts before 09:00 (e.g., 08:30), the hotel is **Yunbo Hotel** (HT-ht06-h05).
- **Condition b (train arrival)**: When the lead guest travels by train (not bus, flight, or car), the hotel is **Yunbo Hotel** (HT-ht06-h04).
- **Condition c (stay duration)**: When the booking covers three consecutive nights, the hotel is **Qinglan Hotel** (HT-ht06-h02).
- **Default**: If none of the conditions apply, the hotel is **Songting Hotel** (HT-ht06-h02).

## Execution Checklist
1. **Check Condition a**: 
   - Meeting starts before 09:00 on the morning after check-in? (e.g., 08:30)
   - If true, select **Yunbo Hotel**.
2. **Check Condition b** (if a is false):
   - Final intercity leg is a train (not bus, flight, or car)?
   - If true, select **Yunbo Hotel**.
3. **Check Condition c** (if a and b are false):
   - Booking covers at least three consecutive nights?
   - If true, select **Qinglan Hotel**.
4. **Default** (if none of the above apply):
   - Select **Songting Hotel**.

## Cautions
- **Condition Order**: Always evaluate conditions in the order a → b → c. The first true condition determines the hotel.
- **Arrival Time**: If the arrival is before 22:00 (e.g., 19:30), condition d is false. This does not override condition a or b.
- **First Visit**: If the lead guest is visiting for the first time (e.g., e = true), this does not directly affect the hotel selection but may influence other conditions.
- **Group Size**: If only one person is traveling (e.g., f = false), this does not directly affect the hotel selection but may influence other conditions.

Current observations and environment feedback always override this skill.