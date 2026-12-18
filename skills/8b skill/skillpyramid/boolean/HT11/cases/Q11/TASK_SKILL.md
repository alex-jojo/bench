# Hotel Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (meeting time), b (train arrival), and c (stay duration) in order. Use the first true condition to determine the hotel. If all are false, use the default.

## Possible Strategies
1. **Check Condition a**: Verify if the meeting starts before 09:00 (08:30 in this case). 
   - **True**: Select **Songting Hotel** (per HT-ht11-h05). 
   - **False**: Proceed to Condition b.
2. **Check Condition b**: Confirm if the lead guest arrives via train (high-speed train in this case). 
   - **True**: Select **Hechuan Hotel** (per HT-ht11-h20). 
   - **False**: Proceed to Condition c.
3. **Check Condition c**: Ensure the booking covers at least three consecutive nights. 
   - **True**: Select **Hechuan Hotel** (per HT-ht11-h06). 
   - **False**: Proceed to default selection.
4. **Default**: If all conditions are false, select based on arrival time (condition d) or other criteria.

## Retrieved Lessons
- **Condition a priority**: Meetings before 09:00 (e.g., 08:30) trigger **Songting Hotel** (HT-ht11-h05). 
- **Train arrival**: High-speed trains (condition b = true) prioritize **Hechuan Hotel** (HT-ht11-h20). 
- **Three-night stays**: Consecutive nights (condition c = true) also select **Hechuan Hotel** (HT-ht11-h06). 
- **Arrival cutoff**: Arrival at 23:00 (after 22:00) meets condition d, but only applies if a, b, c are false (HT-ht11-h02). 

## Execution Checklist
1. **Verify meeting time**: Confirm the first meeting is at 08:30 (condition a = true). 
2. **Check intercity travel**: Confirm the lead guest arrived via high-speed train (condition b = true). 
3. **Confirm stay duration**: The trip includes a one-night stay (condition c = false). 
4. **Evaluate conditions in order**: Since condition a is true, prioritize **Songting Hotel**. 
5. **Final selection**: Select **Songting Hotel** as condition a is met first. 

## Cautions
- **Condition order**: Always evaluate a → b → c strictly. 
- **Avoid conflicts**: If condition a is true, ignore d (arrival time) and other conditions. 
- **Default use**: Only apply the default if all conditions (a, b, c) are explicitly false. 

Current observations and environment feedback always override this skill.