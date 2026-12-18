# Condition-Based Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on trip conditions a (meeting time), b (arrival transport), c (stay duration), and a default fallback. Conditions are evaluated in order: a → b → c → default.

## Possible Strategies
1. **Check condition a**: If the first meeting after check-in starts before 09:00, select **Qinglan Hotel**.
2. **Check condition b**: If arrival is via train (not coach, flight, or car), select **Yunbo Hotel**.
3. **Check condition c**: If the booking covers at least three consecutive nights, select **Hechuan Hotel**.
4. **Default**: If all conditions a, b, c are false, select **Qinglan Hotel**.

## Retrieved Lessons
- **Condition a**: Meeting time determines Qinglan Hotel (confirmed by H05, H10). 
- **Condition b**: Train arrival overrides other conditions and selects Yunbo Hotel (confirmed by H03, H16). 
- **Condition c**: Three consecutive nights select Hechuan Hotel (confirmed by H15, H20). 
- **Default**: Qinglan Hotel is the fallback if all conditions fail (confirmed by H12, H14).

## Execution Checklist
- **Verify condition a**: Is the first meeting strictly before 09:00? (Answer: No, meeting starts at 09:10.) 
- **Verify condition b**: Is the lead guest's arrival via train? (Answer: Yes, intercity train from a neighboring city.) 
- **Apply condition b result**: Select **Yunbo Hotel** as it is the first true condition. 
- **Skip conditions c and default**: Since condition b is true, no further checks are needed.

## Cautions
- Conditions must be evaluated in strict order: **a → b → c → default**. 
- Ensure arrival method (train, coach, flight, car) is correctly parsed. 
- The default selection (**Qinglan Hotel**) is only used if all conditions a, b, c are false. 

Current observations and environment feedback always override this skill.