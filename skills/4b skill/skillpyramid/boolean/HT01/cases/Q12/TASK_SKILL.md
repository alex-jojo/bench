# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the lead guest's train arrival, meeting time, and other conditions.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting time), b (arrival mode), and c (stay duration) sequentially. Use the first true condition.
2. **Train Arrival (Condition b)**: If the lead guest arrives by train, use this condition. Exclude Songting Hotel as per retrieved skills.
3. **Default**: If all three conditions (a, b, c) are false, select Qinglan Hotel based on the default rule.

## Retrieved Lessons
- **Train Arrival (Condition b)**: When the lead guest arrives by train, the hotel is not Songting Hotel (HT-ht01-h17).
- **Default Rule**: If all three conditions (a, b, c) are false, the default is Qinglan Hotel (HT-ht01-h12).

## Execution Checklist
1. **Check Meeting Time (Condition a)**:  
   - Meeting starts before 09:00 on the morning after check-in.  
   - In this case, the meeting is at 14:00, so condition a is false.
2. **Check Arrival Mode (Condition b)**:  
   - Lead guest arrives by train (high-speed train).  
   - Condition b is true, so use this condition.
3. **Check Stay Duration (Condition c)**:  
   - Trip covers one night, so condition c is false.
4. **Apply Train Arrival Rule**:  
   - Since condition b is true, exclude Songting Hotel.  
   - Arrival time is 20:40 (before 22:00), so apply the train arrival rule for pre-22:00 arrivals.  
   - According to HT-ht01-h17 and TrainArrivalHotelSelection, the correct hotel is **Yunbo Hotel**.

## Cautions
- **Condition Order**: Always evaluate conditions in the order a → b → c.
- **Train Arrival**: When condition b is true, Songting Hotel is excluded.
- **Default Rule**: Only apply the default when all three conditions (a, b, c) are false.
- **Arrival Time**: Arrival at 20:40 is before 22:00, so condition d is false but not relevant here.

Current observations and environment feedback always override this skill.