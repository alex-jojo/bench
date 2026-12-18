# Hotel Selection by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. **Evaluate conditions in strict priority order**: 
   - **Condition a**: Meeting starts strictly before 09:00 on the day after check-in (08:59 is true, 09:00 and 09:10 are false).
   - **Condition b**: Lead guest's intercity leg is a train (true for train, false for coach, flight, or car).
   - **Condition c**: Booking covers at least three consecutive nights.
2. **Select hotel associated with the first true condition**:
   - If **a** is true → Select hotel mapped to **a** (e.g., Songting Hotel).
   - If **b** is true → Select hotel mapped to **b** (e.g., Yunbo Hotel).
   - If **c** is true → Select hotel mapped to **c** (e.g., Hechuan Hotel).
3. **If all conditions (a-c) are false**, apply **default selection (Qinglan Hotel)**.

## Retrieved Lessons
- **condition-priority-hotel-assignment**: Prioritize conditions a → b → c with Qinglan Hotel as default. 
- **Feedback Handling**: Incorrect feedback rules out only the submitted label for that observation. Correct feedback confirms the submitted label.

## Execution Checklist
- **Check meeting time**: Confirm first meeting starts at 08:59 (condition a is true).
- **Verify travel method**: Lead guest arrives by intercity coach (condition b is false).
- **Confirm stay duration**: Booking is for 3 consecutive nights (condition c is true).
- **Evaluate arrival time**: Hotel arrival at 21:59 (condition d is false).
- **First visit status**: Lead guest has visited before (condition e is false).
- **Group size**: Only the lead guest is traveling (condition f is false).
- **Select hotel**: First true condition is **a**, so choose **Songting Hotel**.

## Cautions
- Assumes condition-to-hotel mapping not explicitly defined in task structure.
- Feedback may rule out certain hotels (e.g., Songting Hotel for condition a in some cases).
- Default selection (Qinglan Hotel) is only used when all primary conditions (a-c) are false.

Current observations and environment feedback always override this skill.