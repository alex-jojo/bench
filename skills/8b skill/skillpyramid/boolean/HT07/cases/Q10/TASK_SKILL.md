# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on the lead guest's travel details, meeting times, and stay duration.

## Possible Strategies
1. **Evaluate conditions in order**: Check if the meeting starts before 09:00 (condition a), then verify intercity transport type (condition b), then confirm 3-night stay (condition c).
2. **Use feedback to eliminate options**: If a condition is true, use the first true condition to select the hotel. Incorrect feedback rules out specific hotels for certain conditions.
3. **Prioritize conditions**: Condition a (early meeting) takes precedence over b (transport type) and c (stay duration).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Rules out Qinglan Hotel (HT-ht07-h18). 
- **Condition c (3-night stay) + e (first visit = false)**: Rules out Yunbo Hotel (HT-ht07-h10). 
- **Condition b (train travel)**: Selects Songting Hotel (HT-ht07-h06), but this does not apply here since the lead guest arrived by coach.

## Execution Checklist
1. **Check meeting time**: Confirm the first meeting starts at 08:59 (condition a = true).
2. **Verify transport type**: The lead guest arrived by intercity coach (condition b = false).
3. **Confirm stay duration**: The booking is for 3 consecutive nights (condition c = true).
4. **Apply condition priority**: Since condition a is true, use it to select the hotel.
5. **Eliminate invalid options**: 
   - Qinglan Hotel is ruled out for condition a (HT-ht07-h18).
   - Yunbo Hotel is ruled out for condition c + e (HT-ht07-h10).
   - Hechuan Hotel is invalid due to condition a (HT-ht07-h03).
6. **Select remaining option**: Songting Hotel is the only valid choice.

## Cautions
- Feedback may invalidate assumptions about condition-hotel mappings. Always verify against current observation.
- If multiple conditions apply, the order of evaluation (a → b → c) must be strictly followed.
- Ensure the selected hotel aligns with all valid conditions and feedback.

Current observations and environment feedback always override this skill.