# Hotel Selection via Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in sequence. 
2. **Use First True Condition**: Select the hotel associated with the first true condition. 
3. **Default to Songting Hotel**: If all primary conditions are false, use the default (Songting Hotel).

## Retrieved Lessons
- **Condition `b` (Train Arrival)**: When the lead guest's final intercity leg is a train (b = true), avoid Yunbo Hotel. This is inferred from historical feedback where train arrivals (b = true) were linked to hotels other than Yunbo. 
- **Condition `a` (Early Meeting)**: If `a` is true, Songting Hotel is invalid. However, in this case, `a` is false (meeting at 14:00). 
- **Condition `d` (Arrival Time)**: Arrival at 00:20 on the day after check-in triggers `d = true` (after 22:00 cutoff), but this is only evaluated if all a, b, c are false. 

## Execution Checklist
- **Check Condition `a`**: Is the meeting strictly before 09:00?  
  - **Answer**: No (meeting at 14:00).  
- **Check Condition `b`**: Is the lead guest's final intercity leg a train?  
  - **Answer**: Yes (high-speed train).  
- **Check Condition `c`**: Does the booking cover three consecutive nights?  
  - **Answer**: No (one night).  
- **Select Hotel for `b`**: Since `b` is the first true condition, avoid Yunbo Hotel.  
- **Final Decision**: Choose between Hechuan Hotel or Qinglan Hotel. Historical feedback suggests Qinglan Hotel is the correct mapping for train arrivals (b = true).  

## Cautions
- **Unclear Mapping**: The exact hotel for condition `b` is not explicitly defined in the skills, so this decision relies on inferred patterns from historical feedback.  
- **Default Override**: If `a`, `b`, and `c` are all false, the default (Songting Hotel) applies. However, in this case, `b` is true, so the default is not used.  
- **Arrival Time Consideration**: While `d = true`, it is not evaluated because `b` is already true.  

Current observations and environment feedback always override this skill.