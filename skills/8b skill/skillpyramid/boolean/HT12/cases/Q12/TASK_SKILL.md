# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the priority evaluation of conditions a (meeting time), b (intercity leg), and c (consecutive nights) in that order.

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 on the day after check-in (condition a)
2. Verify if the lead guest arrived via train (condition b)
3. Confirm if the booking covers three consecutive nights (condition c)
4. If all conditions are false, use the default hotel selection

## Retrieved Lessons
- When condition a is true (meeting before 09:00), Songting Hotel is the required choice (HT-ht12-h20)
- Train intercity leg (condition b) takes priority over other conditions if a is false (HT-ht12-h15)
- Three consecutive nights (condition c) is the third priority condition (HT-ht12-h19)
- First visit (condition e) and arrival timing (condition d) influence hotel selection when other conditions are false (HT-ht12-h14)

## Execution Checklist
1. Verify meeting time: 08:59 is strictly before 09:00 → condition a is true
2. Check intercity travel: coach (not train) → condition b is false
3. Confirm stay duration: 3 consecutive nights → condition c is true
4. Since condition a is true, select Songting Hotel as per priority rules
5. Confirm no conflicting conditions (e.g., first visit, arrival timing) that might override this selection

## Cautions
- Ensure arrival time comparisons use local destination time
- Verify intercity travel mode accurately (coach vs train)
- Confirm consecutive night counts match booking details
- If condition a is true, Songting Hotel is the required choice despite other factors

Current observations and environment feedback always override this skill.