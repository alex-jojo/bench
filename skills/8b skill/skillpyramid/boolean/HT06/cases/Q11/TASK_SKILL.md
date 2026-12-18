# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel under the company's travel policy by evaluating conditions in a prioritized order (a → b → c) and using the first true condition to determine the hotel. If all conditions are false, use the default option based on arrival timing and other factors.

## Possible Strategies
1. **Check Condition a**: Determine if the first meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel associated with condition a.
2. **Check Condition b**: Verify if the lead guest's intercity leg is a train. If true, select Qinglan Hotel (as per HT-ht06-h10).
3. **Check Condition c**: Confirm if the booking covers three consecutive nights. If true, select the hotel associated with condition c.
4. **Default Option**: If all three conditions are false, use the default selection based on arrival timing (d) and other factors.

## Retrieved Lessons
- **Condition a priority**: When condition a is true (meeting before 09:00), Qinglan Hotel is ruled out (HT-ht06-h01, HT-ht06-h12).
- **Train arrival (b)**: If the lead guest arrives by train, Qinglan Hotel is the correct choice (HT-ht06-h10, HT-ht06-h15).
- **Default fallback**: The default is used only when a, b, and c are all false, considering factors like arrival timing (d), first visit (e), and group size (f).

## Execution Checklist
1. **Evaluate Condition a**: 
   - Meeting starts at 08:59 → **Condition a is true**.
   - **Qinglan Hotel is excluded** based on historical feedback.
2. **Evaluate Condition b**: 
   - Lead guest arrives by intercity coach → **Condition b is false**.
3. **Evaluate Condition c**: 
   - Booking covers 3 consecutive nights → **Condition c is true**.
4. **Final Decision**: 
   - Since condition a is true and Qinglan is excluded, select the hotel associated with condition a. 
   - If no direct mapping exists, prioritize hotels not ruled out (e.g., Yunbo Hotel).

## Cautions
- **Avoid assumptions**: Do not assume condition relationships not explicitly stated in the task.
- **Condition priority**: Always evaluate a before b and c.
- **Default usage**: Only use the default if all three conditions (a, b, c) are false.
- **Feedback dependency**: Historical feedback (e.g., incorrect submissions) may exclude certain hotels but does not definitively map conditions to hotels.

Current observations and environment feedback always override this skill.