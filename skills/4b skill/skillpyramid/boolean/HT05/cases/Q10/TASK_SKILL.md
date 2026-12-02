# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's final intercity leg (train arrival) and other conditions.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition b). 
2. If true, select Hechuan Hotel as per train arrival logic.
3. If false, evaluate other conditions in order: meeting time (a), stay duration (c), arrival time (d), and first visit (e), group size (f).

## Retrieved Lessons
- HT-ht05-h12: When condition b (train arrival) is true, select Hechuan Hotel regardless of other factors.
- HT-ht05-h18: Prioritize train arrival (b) over meeting time (a) or other conditions.
- HT-ht05-h10: If condition b is true, Hechuan Hotel is selected.

## Execution Checklist
1. **Check condition b**: The lead guest's final leg is a high-speed train (true).
2. **Apply train arrival logic**: Since condition b is true, select Hechuan Hotel.
3. **Verify other conditions**: 
   - Condition a (meeting before 09:00): False (meeting at 14:00).
   - Condition c (three nights): False (one night).
   - Condition d (arrival after 22:00): False (20:40).
   - Condition e (first visit): True.
   - Condition f (at least two travelers): True.
4. **Final decision**: Hechuan Hotel is selected due to condition b being true.

## Cautions
- Always evaluate conditions in order. Condition b (train arrival) takes precedence.
- Ensure the lead guest's final leg is indeed a train (high-speed, conventional passenger train).
- If condition b is false, check other conditions sequentially.
- Current observations and environment feedback always override this skill.